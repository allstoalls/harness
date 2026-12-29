# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_5327___2fe46fb652 = True
    with state._heap.frame(state, (local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l181_d33c509333_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("logger")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l186_9ff616a9ae_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l186_9ff616a9ae_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "error"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l187_a8ac76b31e_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l186_9ff616a9ae_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l187_a8ac76b31e_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l188_42f5e9db0d_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l188_42f5e9db0d_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l186_9ff616a9ae_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l187_a8ac76b31e_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l185_cf50a3ed13_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l189_8a5c294126_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l189_8a5c294126_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_25, value_27, value_29, value_36)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3, local_t2p_l313_f74b5ddcdd_4, local_t2p_l314_1c638b37ab_5, local_t2p_l315_124c45f2b1_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3 = True
    with state._heap.frame(state, (local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3, local_t2p_l313_f74b5ddcdd_4, local_t2p_l314_1c638b37ab_5, local_t2p_l315_124c45f2b1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l315_124c45f2b1_6.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_2a7e611e38 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_2a7e611e38(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2, local_t2p_l319_55f9447d0a_3, local_t2p_l320_011cf9de93_4, local_t2p_l321_fbd27d887b_5, local_t2p_l322_de35ee4485_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_2a7e611e38"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_2a7e611e38, unit_065c0f55de4e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_2a7e611e38:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_2a7e611e38 = True
    with state._heap.frame(state, (local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2, local_t2p_l319_55f9447d0a_3, local_t2p_l320_011cf9de93_4, local_t2p_l321_fbd27d887b_5, local_t2p_l322_de35ee4485_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l322_de35ee4485_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l322_de35ee4485_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l316_152145f1e3_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l317_421895d534_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l318_9016ab678c_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l319_55f9447d0a_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l320_011cf9de93_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l321_fbd27d887b_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture1.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture3.get()
                                value_37 = _Cell(value_36)
                                value_38 = capture4.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture5.get()
                                value_41 = _Cell(value_40)
                                return value_27(value_30, value_32, value_35, value_37, value_39, value_41)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_142_d945593aa3), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_42 = _roots.keep(value_27(value_16, value_18, value_20, value_22, value_24, value_26))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l322_de35ee4485_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l316_152145f1e3_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l317_421895d534_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l318_9016ab678c_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l319_55f9447d0a_3.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l320_011cf9de93_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l321_fbd27d887b_5.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                                value_67 = _Cell(value_66)
                                value_68 = capture3.get()
                                value_69 = _Cell(value_68)
                                value_70 = capture4.get()
                                value_71 = _Cell(value_70)
                                value_72 = capture5.get()
                                value_73 = _Cell(value_72)
                                return value_59(value_62, value_64, value_67, value_69, value_71, value_73)
                            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_142_65e607d033), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_74 = _roots.keep(value_59(value_48, value_50, value_52, value_54, value_56, value_58))
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_75)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_197a3a4663 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_197a3a4663(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4, local_t2p_l342_b343c6b969_5, local_t2p_l343_a5205c3b57_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_197a3a4663"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_197a3a4663, unit_5bbac5f8a3a6, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_197a3a4663:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_197a3a4663 = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4, local_t2p_l342_b343c6b969_5, local_t2p_l343_a5205c3b57_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l343_a5205c3b57_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l343_a5205c3b57_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l337_e2a8cb9c5b_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l338_73e917c1d2_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l339_697156627f_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l340_8671252379_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l341_e05c5baa67_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l342_b343c6b969_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_142_9affa2d500(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture1.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture3.get()
                                value_37 = _Cell(value_36)
                                value_38 = capture4.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture5.get()
                                value_41 = _Cell(value_40)
                                return value_27(value_30, value_32, value_35, value_37, value_39, value_41)
                            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_142_9affa2d500, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_142_9affa2d500), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_42 = _roots.keep(value_27(value_16, value_18, value_20, value_22, value_24, value_26))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l343_a5205c3b57_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l337_e2a8cb9c5b_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l338_73e917c1d2_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l339_697156627f_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l340_8671252379_3.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l341_e05c5baa67_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l342_b343c6b969_5.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                                value_67 = _Cell(value_66)
                                value_68 = capture3.get()
                                value_69 = _Cell(value_68)
                                value_70 = capture4.get()
                                value_71 = _Cell(value_70)
                                value_72 = capture5.get()
                                value_73 = _Cell(value_72)
                                return value_59(value_62, value_64, value_67, value_69, value_71, value_73)
                            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_74 = _roots.keep(value_59(value_48, value_50, value_52, value_54, value_56, value_58))
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_75)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2, local_t2p_l393_684f42a4bb_3, local_t2p_l394_ee865972b1_4, local_t2p_l395_a63f6b0a08_5, local_t2p_l396_9ca710b6bd_6, local_t2p_l397_42544d1d8d_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a, unit_3d0c4d3b503e, unit_4d00454b338b, unit_4d89f1d7a209, unit_51fda80c043a, unit_5af20307eeeb, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a = True
    with state._heap.frame(state, (local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2, local_t2p_l393_684f42a4bb_3, local_t2p_l394_ee865972b1_4, local_t2p_l395_a63f6b0a08_5, local_t2p_l396_9ca710b6bd_6, local_t2p_l397_42544d1d8d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("safeCollect")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l398_6356d2a8f4_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("effect")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l399_3667e9a70a_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l398_6356d2a8f4_11.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("safeCollect")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l390_a7b6cdc305_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l392_0156687b58_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1326_6cdc99fd8e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        return value_28(value_30, value_33)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1326_6cdc99fd8e, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_1326_6cdc99fd8e), (state, capture0, capture1,))
                value_34 = _roots.keep(value_28(value_25, value_27))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_19, value_20, value_21, value_22, value_23, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l399_3667e9a70a_15.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l392_0156687b58_2.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("execute")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l400_502dc902b0_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l400_502dc902b0_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l400_502dc902b0_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = "call"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l401_708029a851_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l401_708029a851_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l400_502dc902b0_44
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l401_708029a851_51
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_54, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l402_f15f260e94_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l402_f15f260e94_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l402_f15f260e94_57
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l400_502dc902b0_44
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l401_708029a851_51
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    with _roots.heap.scope_context:
                        try:
                            value_65 = local_t2p_l391_0a6d4143c5_1.get()
                            value_66 = _Cell(value_65)
                            value_67 = _Vector([value_66], 1)
                            local_t2p_l403_6b35d8057f_67 = _roots.bind(_Cell(value_67))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l403_6b35d8057f_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_60, value_62, value_64, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_74)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l404_5f22ac6c13_75 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_77 = local_t2p_l404_5f22ac6c13_75
                    if value_77:
                        _stmt_stack.append([])
                        try:
                            value_78 = local_t2p_l399_3667e9a70a_15.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsTypeof_132111____8a12ae327f(state, value_81)
                            value_83 = value_82
                            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = "function"
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_85, value_88)
                            value_90 = value_89
                            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_92)
                            if value_93:
                                try:
                                    local_t2p_l404_5f22ac6c13_75 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_94 = local_t2p_l392_0156687b58_2.get()
                                            local_t2p_l405_1e5446f27f_94 = value_94
                                            _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_94)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_96 = local_t2p_l405_1e5446f27f_94
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = "collect"
                                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_97, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            local_t2p_l406_d8306e591d_101 = value_101
                                            _roots.scopes[-1].append(local_t2p_l406_d8306e591d_101)
                                        with _roots.heap.statement_context:
                                            value_103 = local_t2p_l405_1e5446f27f_94
                                            value_104 = _Cell(value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = local_t2p_l406_d8306e591d_101
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_104, value_106)
                                            _stmt_stack[-1].append(value_107)
                                            local_t2p_l407_abe4c55afc_107 = value_107
                                            _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_107)
                                        value_109 = local_t2p_l407_abe4c55afc_107
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l405_1e5446f27f_94
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = local_t2p_l406_d8306e591d_101
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        def value_115():
                                            nonlocal local_t2p_l404_5f22ac6c13_75
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_116 = local_t2p_l399_3667e9a70a_15.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _roots.keep(_Vector([value_119], 1))
                                                    local_t2p_l408_0278637f05_120 = _roots.bind(_Cell(value_120))
                                                value_122 = _roots.keep(local_t2p_l408_0278637f05_120)
                                                value_123 = value_122
                                            return value_123
                                        value_124 = _roots.keep(value_115())
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_110, value_112, value_114, value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = value_126
                                    raise _Return(value_127)
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_128 = local_t2p_l404_5f22ac6c13_75
                    if value_128:
                        _stmt_stack.append([])
                        try:
                            value_129 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell("isNullable")
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell("isNullable")
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_130, value_131, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l399_3667e9a70a_15.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _roots.keep(_Vector([value_140], 1))
                                    local_t2p_l409_9f61996219_141 = _roots.bind(_Cell(value_141))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_143 = _roots.keep(local_t2p_l409_9f61996219_141)
                                value_144 = value_143
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("isNullable")
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(True)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_134, value_136, value_145, value_146, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_149)
                            if value_150:
                                try:
                                    local_t2p_l404_5f22ac6c13_75 = False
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
                    value_151 = local_t2p_l404_5f22ac6c13_75
                    if value_151:
                        _stmt_stack.append([])
                        try:
                            value_152 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell("isObject")
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell("isObject")
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_153, value_154, value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_160 = local_t2p_l399_3667e9a70a_15.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _roots.keep(_Vector([value_163], 1))
                                    local_t2p_l410_988862de5b_164 = _roots.bind(_Cell(value_164))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_166 = _roots.keep(local_t2p_l410_988862de5b_164)
                                value_167 = value_166
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell("isObject")
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(True)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_157, value_159, value_168, value_169, value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_172)
                            value_174 = not (value_173)
                            value_175 = value_174
                            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_175,))
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_177)
                            if value_178:
                                try:
                                    local_t2p_l404_5f22ac6c13_75 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_179 = _Cell("TypeError")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(True)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_179, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_183 = "Invalid effect"
                                            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                            value_185 = _Cell(value_184)
                                            value_186 = _Vector([value_185], 1)
                                            local_t2p_l411_d1da75cbbd_186 = _roots.bind(_Cell(value_186))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_188 = _roots.keep(local_t2p_l411_d1da75cbbd_186)
                                        value_189 = value_188
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_182, value_190)
                                    _stmt_stack[-1].append(value_191)
                                    raise _Thrown("_exception_e18b50ad06c684", value_191, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_192 = local_t2p_l404_5f22ac6c13_75
                    if value_192:
                        _stmt_stack.append([])
                        try:
                            value_193 = local_t2p_l399_3667e9a70a_15.get()
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = "then"
                            value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIn_392927____734d104ebe(state, value_196, value_199)
                            value_201 = value_200
                            value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_203)
                            if value_204:
                                try:
                                    local_t2p_l404_5f22ac6c13_75 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_205 = local_t2p_l399_3667e9a70a_15.get()
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell(value_205)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206)
                                            _stmt_stack[-1].append(value_207)
                                            local_t2p_l412_d6f2a82f83_207 = value_207
                                            _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_207)
                                        with _roots.heap.statement_context:
                                            value_209 = local_t2p_l412_d6f2a82f83_207
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = "then"
                                            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _Cell(value_212)
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_210, value_213)
                                            _stmt_stack[-1].append(value_214)
                                            local_t2p_l413_db0194291d_214 = value_214
                                            _roots.scopes[-1].append(local_t2p_l413_db0194291d_214)
                                        with _roots.heap.statement_context:
                                            value_216 = local_t2p_l412_d6f2a82f83_207
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = local_t2p_l413_db0194291d_214
                                            value_219 = _Cell(value_218)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_217, value_219)
                                            _stmt_stack[-1].append(value_220)
                                            local_t2p_l414_2e85eb511f_220 = value_220
                                            _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_220)
                                        value_222 = local_t2p_l414_2e85eb511f_220
                                        value_223 = _Cell(value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = local_t2p_l412_d6f2a82f83_207
                                        value_225 = _Cell(value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = local_t2p_l413_db0194291d_214
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        def value_228():
                                            nonlocal local_t2p_l404_5f22ac6c13_75
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_229 = local_t2p_l398_6356d2a8f4_11.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = _roots.keep(_Vector([value_232], 1))
                                                    local_t2p_l415_301f0c8f2d_233 = _roots.bind(_Cell(value_233))
                                                value_235 = _roots.keep(local_t2p_l415_301f0c8f2d_233)
                                                value_236 = value_235
                                            return value_236
                                        value_237 = _roots.keep(value_228())
                                        value_238 = _Cell(value_237)
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_223, value_225, value_227, value_238)
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = value_239
                                    raise _Return(value_240)
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_241 = local_t2p_l404_5f22ac6c13_75
                    if value_241:
                        with _roots.heap.statement_context:
                            value_242 = local_t2p_l399_3667e9a70a_15.get()
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_246)
                            value_247 = _Cell(True)
                            _stmt_stack[-1].append(value_247)
                            value_248 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_246, value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell("iterator")
                            _stmt_stack[-1].append(value_250)
                            value_251 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_249, value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIn_392927____734d104ebe(state, value_245, value_252)
                            value_254 = value_253
                            value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_254,))
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell(value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_256)
                            if value_257:
                                with _roots.heap.scope_context:
                                    try:
                                        local_t2p_l404_5f22ac6c13_75 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_258 = _Cell("iter")
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(False)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_258, value_259)
                                        _stmt_stack[-1].append(value_260)
                                        local_t2p_l416_80449e707c_260 = _roots.bind(_Cell(value_260))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_262():
                                            nonlocal local_t2p_l404_5f22ac6c13_75
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_263 = local_t2p_l397_42544d1d8d_7.get()
                                                    local_t2p_l417_d86c330bbb_263 = value_263
                                                    _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_263)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_265 = "error"
                                                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                                                    local_t2p_l418_86f5d81ddc_266 = value_266
                                                    _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_266)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_268 = _Cell("Error")
                                                        _stmt_stack[-1].append(value_268)
                                                        value_269 = _Cell(True)
                                                        _stmt_stack[-1].append(value_269)
                                                        value_270 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_268, value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = _Cell(value_270)
                                                        _stmt_stack[-1].append(value_271)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_272 = _Vector([], 0)
                                                                local_t2p_l419_2e543eb58d_272 = _roots.bind(_Cell(value_272))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_274 = _roots.keep(local_t2p_l419_2e543eb58d_272)
                                                            value_275 = value_274
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_271, value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        local_t2p_l420_2323411c5e_277 = value_277
                                                        _roots.scopes[-1].append(local_t2p_l420_2323411c5e_277)
                                                    with _roots.heap.statement_context:
                                                        value_279 = local_t2p_l417_d86c330bbb_263
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = local_t2p_l418_86f5d81ddc_266
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = local_t2p_l420_2323411c5e_277
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = _Cell(True)
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_280, value_282, value_284, value_285)
                                                    value_287 = local_t2p_l420_2323411c5e_277
                                                    value_288 = value_287
                                                value_289 = _roots.keep(value_288)
                                            return value_289
                                        value_290 = _roots.keep(value_262())
                                    with _roots.heap.statement_context:
                                        value_291 = local_t2p_l416_80449e707c_260.get()
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = _Cell(value_291)
                                        _stmt_stack[-1].append(value_292)
                                        def value_293():
                                            nonlocal local_t2p_l404_5f22ac6c13_75
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_294 = local_t2p_l399_3667e9a70a_15.get()
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = _Cell(value_294)
                                                    _stmt_stack[-1].append(value_295)
                                                    value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    local_t2p_l421_8683cd7679_296 = value_296
                                                    _roots.scopes[-1].append(local_t2p_l421_8683cd7679_296)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_298 = local_t2p_l421_8683cd7679_296
                                                    value_299 = _Cell(value_298)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell("Symbol")
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _Cell(True)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_300, value_301)
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = _Cell(value_302)
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = _Cell("iterator")
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_303, value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = _Cell(value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_299, value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    local_t2p_l422_e0d8907585_307 = value_307
                                                    _roots.scopes[-1].append(local_t2p_l422_e0d8907585_307)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_309 = local_t2p_l421_8683cd7679_296
                                                    value_310 = _Cell(value_309)
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = local_t2p_l422_e0d8907585_307
                                                    value_312 = _Cell(value_311)
                                                    _stmt_stack[-1].append(value_312)
                                                    value_313 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_310, value_312)
                                                    _stmt_stack[-1].append(value_313)
                                                    local_t2p_l423_fc274b76e1_313 = value_313
                                                    _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_313)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_315 = local_t2p_l423_fc274b76e1_313
                                                value_316 = _Cell(value_315)
                                                _stmt_stack[-1].append(value_316)
                                                value_317 = local_t2p_l421_8683cd7679_296
                                                value_318 = _Cell(value_317)
                                                _stmt_stack[-1].append(value_318)
                                                value_319 = local_t2p_l422_e0d8907585_307
                                                value_320 = _Cell(value_319)
                                                _stmt_stack[-1].append(value_320)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_321 = _Vector([], 0)
                                                        local_t2p_l424_7b20a309d4_321 = _roots.bind(_Cell(value_321))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_323 = _roots.keep(local_t2p_l424_7b20a309d4_321)
                                                    value_324 = value_323
                                                value_325 = _Cell(value_324)
                                                _stmt_stack[-1].append(value_325)
                                                value_326 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_316, value_318, value_320, value_325)
                                                _stmt_stack[-1].append(value_326)
                                                value_327 = value_326
                                            return value_327
                                        value_328 = _roots.keep(value_293())
                                        value_329 = _Cell(value_328)
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_292, value_329)
                                    with _roots.heap.statement_context:
                                        while True:
                                            _stmt_stack.append([])
                                            try:
                                                value_331 = True
                                                value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_331,))
                                                _stmt_stack[-1].append(value_332)
                                                value_333 = _Cell(value_332)
                                                _stmt_stack[-1].append(value_333)
                                                value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_333)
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
                                            if not value_335:
                                                break
                                            try:
                                                def value_336():
                                                    nonlocal local_t2p_l404_5f22ac6c13_75
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_337 = _Cell("result")
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = _Cell(False)
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_337, value_338)
                                                            _stmt_stack[-1].append(value_339)
                                                            local_t2p_l425_ecf64a3b95_339 = value_339
                                                            _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_339)
                                                        with _roots.heap.statement_context:
                                                            value_341 = local_t2p_l425_ecf64a3b95_339
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_343 = local_t2p_l416_80449e707c_260.get()
                                                                    _stmt_stack[-1].append(value_343)
                                                                    value_344 = _Cell(value_343)
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                                                    _stmt_stack[-1].append(value_345)
                                                                    local_t2p_l426_7af04a8f4d_345 = value_345
                                                                    _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_345)
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l426_7af04a8f4d_345
                                                                    value_348 = _Cell(value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    value_349 = "next"
                                                                    value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_348, value_351)
                                                                    _stmt_stack[-1].append(value_352)
                                                                    local_t2p_l427_7597dba74e_352 = value_352
                                                                    _roots.scopes[-1].append(local_t2p_l427_7597dba74e_352)
                                                                with _roots.heap.statement_context:
                                                                    value_354 = local_t2p_l426_7af04a8f4d_345
                                                                    value_355 = _Cell(value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = local_t2p_l427_7597dba74e_352
                                                                    value_357 = _Cell(value_356)
                                                                    _stmt_stack[-1].append(value_357)
                                                                    value_358 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_355, value_357)
                                                                    _stmt_stack[-1].append(value_358)
                                                                    local_t2p_l428_bb839307d8_358 = value_358
                                                                    _roots.scopes[-1].append(local_t2p_l428_bb839307d8_358)
                                                                value_360 = local_t2p_l428_bb839307d8_358
                                                                value_361 = _Cell(value_360)
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = local_t2p_l426_7af04a8f4d_345
                                                                value_363 = _Cell(value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = local_t2p_l427_7597dba74e_352
                                                                value_365 = _Cell(value_364)
                                                                _stmt_stack[-1].append(value_365)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_366 = _Vector([], 0)
                                                                        local_t2p_l429_566fb868c4_366 = _roots.bind(_Cell(value_366))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_368 = _roots.keep(local_t2p_l429_566fb868c4_366)
                                                                    value_369 = value_368
                                                                value_370 = _Cell(value_369)
                                                                _stmt_stack[-1].append(value_370)
                                                                value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_361, value_363, value_365, value_370)
                                                                _stmt_stack[-1].append(value_371)
                                                                value_372 = value_371
                                                            value_373 = _Cell(value_372)
                                                            _stmt_stack[-1].append(value_373)
                                                            value_374 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_342, value_373)
                                                        with _roots.heap.statement_context:
                                                            value_375 = local_t2p_l398_6356d2a8f4_11.get()
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376)
                                                            _stmt_stack[-1].append(value_377)
                                                            value_378 = _Cell(value_377)
                                                            _stmt_stack[-1].append(value_378)
                                                            value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_379)
                                                            value_380 = _Cell(value_379)
                                                            _stmt_stack[-1].append(value_380)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_381 = local_t2p_l425_ecf64a3b95_339
                                                                    value_382 = _Cell(value_381)
                                                                    _stmt_stack[-1].append(value_382)
                                                                    value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382)
                                                                    _stmt_stack[-1].append(value_383)
                                                                    value_384 = _Cell(value_383)
                                                                    _stmt_stack[-1].append(value_384)
                                                                    value_385 = _Cell("value")
                                                                    _stmt_stack[-1].append(value_385)
                                                                    value_386 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_384, value_385)
                                                                    _stmt_stack[-1].append(value_386)
                                                                    value_387 = _Cell(value_386)
                                                                    _stmt_stack[-1].append(value_387)
                                                                    value_388 = _roots.keep(_Vector([value_387], 1))
                                                                    local_t2p_l430_688a88d892_388 = _roots.bind(_Cell(value_388))
                                                                value_390 = _roots.keep(local_t2p_l430_688a88d892_388)
                                                                value_391 = value_390
                                                            value_392 = _Cell(value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = _Cell("safeCollect")
                                                            _stmt_stack[-1].append(value_393)
                                                            value_394 = _Cell(True)
                                                            _stmt_stack[-1].append(value_394)
                                                            value_395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_378, value_380, value_392, value_393, value_394)
                                                            _stmt_stack[-1].append(value_395)
                                                        with _roots.heap.statement_context:
                                                            value_396 = local_t2p_l425_ecf64a3b95_339
                                                            value_397 = _Cell(value_396)
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = _Cell(value_398)
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell("done")
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_399, value_400)
                                                            _stmt_stack[-1].append(value_401)
                                                            value_402 = _Cell(value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_402)
                                                            if value_403:
                                                                with _roots.heap.statement_context:
                                                                    value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_404)
                                                                    raise _Return(value_404)
                                                            else:
                                                                pass
                                                value_336()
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
                            else:
                                pass
                    else:
                        pass
                with _roots.heap.statement_context:
                    value_405 = local_t2p_l404_5f22ac6c13_75
                    if value_405:
                        with _roots.heap.statement_context:
                            value_406 = local_t2p_l399_3667e9a70a_15.get()
                            _stmt_stack[-1].append(value_406)
                            value_407 = _Cell(value_406)
                            _stmt_stack[-1].append(value_407)
                            value_408 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_407)
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_410)
                            value_411 = _Cell(True)
                            _stmt_stack[-1].append(value_411)
                            value_412 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_410, value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = _Cell("asyncIterator")
                            _stmt_stack[-1].append(value_414)
                            value_415 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_413, value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIn_392927____734d104ebe(state, value_409, value_416)
                            value_418 = value_417
                            value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_418,))
                            _stmt_stack[-1].append(value_419)
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_420)
                            if value_421:
                                with _roots.heap.scope_context:
                                    try:
                                        local_t2p_l404_5f22ac6c13_75 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_422 = _Cell("iter")
                                        _stmt_stack[-1].append(value_422)
                                        value_423 = _Cell(False)
                                        _stmt_stack[-1].append(value_423)
                                        value_424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_422, value_423)
                                        _stmt_stack[-1].append(value_424)
                                        local_t2p_l431_a3c7a6ae7b_424 = value_424
                                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_424)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_426 = local_t2p_l431_a3c7a6ae7b_424
                                        value_427 = _Cell(value_426)
                                        _stmt_stack[-1].append(value_427)
                                        def value_428():
                                            nonlocal local_t2p_l404_5f22ac6c13_75
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_429 = local_t2p_l399_3667e9a70a_15.get()
                                                    _stmt_stack[-1].append(value_429)
                                                    value_430 = _Cell(value_429)
                                                    _stmt_stack[-1].append(value_430)
                                                    value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_430)
                                                    _stmt_stack[-1].append(value_431)
                                                    local_t2p_l432_a407c87dff_431 = value_431
                                                    _roots.scopes[-1].append(local_t2p_l432_a407c87dff_431)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_433 = local_t2p_l432_a407c87dff_431
                                                    value_434 = _Cell(value_433)
                                                    _stmt_stack[-1].append(value_434)
                                                    value_435 = _Cell("Symbol")
                                                    _stmt_stack[-1].append(value_435)
                                                    value_436 = _Cell(True)
                                                    _stmt_stack[-1].append(value_436)
                                                    value_437 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_435, value_436)
                                                    _stmt_stack[-1].append(value_437)
                                                    value_438 = _Cell(value_437)
                                                    _stmt_stack[-1].append(value_438)
                                                    value_439 = _Cell("asyncIterator")
                                                    _stmt_stack[-1].append(value_439)
                                                    value_440 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_438, value_439)
                                                    _stmt_stack[-1].append(value_440)
                                                    value_441 = _Cell(value_440)
                                                    _stmt_stack[-1].append(value_441)
                                                    value_442 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_434, value_441)
                                                    _stmt_stack[-1].append(value_442)
                                                    local_t2p_l433_9754cc4ce1_442 = value_442
                                                    _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_442)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_444 = local_t2p_l432_a407c87dff_431
                                                    value_445 = _Cell(value_444)
                                                    _stmt_stack[-1].append(value_445)
                                                    value_446 = local_t2p_l433_9754cc4ce1_442
                                                    value_447 = _Cell(value_446)
                                                    _stmt_stack[-1].append(value_447)
                                                    value_448 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_445, value_447)
                                                    _stmt_stack[-1].append(value_448)
                                                    local_t2p_l434_82ee72bd7a_448 = value_448
                                                    _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_448)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_450 = local_t2p_l434_82ee72bd7a_448
                                                value_451 = _Cell(value_450)
                                                _stmt_stack[-1].append(value_451)
                                                value_452 = local_t2p_l432_a407c87dff_431
                                                value_453 = _Cell(value_452)
                                                _stmt_stack[-1].append(value_453)
                                                value_454 = local_t2p_l433_9754cc4ce1_442
                                                value_455 = _Cell(value_454)
                                                _stmt_stack[-1].append(value_455)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_456 = _Vector([], 0)
                                                        local_t2p_l435_db9aa165d2_456 = _roots.bind(_Cell(value_456))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_458 = _roots.keep(local_t2p_l435_db9aa165d2_456)
                                                    value_459 = value_458
                                                value_460 = _Cell(value_459)
                                                _stmt_stack[-1].append(value_460)
                                                value_461 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_451, value_453, value_455, value_460)
                                                _stmt_stack[-1].append(value_461)
                                                value_462 = value_461
                                            return value_462
                                        value_463 = _roots.keep(value_428())
                                        value_464 = _Cell(value_463)
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_427, value_464)
                                    _stmt_stack.append([])
                                    try:
                                        value_466 = _Cell("")
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_467)
                                        value_468 = local_t2p_l392_0156687b58_2.get()
                                        _stmt_stack[-1].append(value_468)
                                        value_469 = _Cell(value_468)
                                        _stmt_stack[-1].append(value_469)
                                        value_470 = local_t2p_l393_684f42a4bb_3.get()
                                        _stmt_stack[-1].append(value_470)
                                        value_471 = _Cell(value_470)
                                        _stmt_stack[-1].append(value_471)
                                        value_472 = local_t2p_l397_42544d1d8d_7.get()
                                        _stmt_stack[-1].append(value_472)
                                        value_473 = _Cell(value_472)
                                        _stmt_stack[-1].append(value_473)
                                        value_474 = local_t2p_l398_6356d2a8f4_11.get()
                                        _stmt_stack[-1].append(value_474)
                                        value_475 = _Cell(value_474)
                                        _stmt_stack[-1].append(value_475)
                                        value_476 = local_t2p_l431_a3c7a6ae7b_424
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = local_t2p_l390_a7b6cdc305_0.get()
                                        _stmt_stack[-1].append(value_478)
                                        value_479 = _Cell(value_478)
                                        _stmt_stack[-1].append(value_479)
                                        def value_480(capture0, capture1, capture2, capture3, capture4, capture5):
                                            def invoke(argument6, argument7):
                                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_9aafea1db7(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                            def clone():
                                                value_481 = capture0.get()
                                                value_482 = _storage._copy_e18b50ad06c684(value_481, True)
                                                value_483 = _Cell(value_482)
                                                value_484 = capture1.get()
                                                value_485 = _Cell(value_484)
                                                value_486 = capture2.get()
                                                value_487 = _storage._copy_e18b50ad06c684(value_486, True)
                                                value_488 = _Cell(value_487)
                                                value_489 = capture3.get()
                                                value_490 = _Cell(value_489)
                                                value_491 = capture4.get()
                                                value_492 = _Cell(value_491)
                                                value_493 = capture5.get()
                                                value_494 = _Cell(value_493)
                                                return value_480(value_483, value_485, value_488, value_490, value_492, value_494)
                                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_9aafea1db7, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_9aafea1db7), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                        value_495 = _roots.keep(value_480(value_469, value_471, value_473, value_475, value_477, value_479))
                                        value_496 = _Cell(value_495)
                                        _stmt_stack[-1].append(value_496)
                                        value_497 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAsyncFunction_72145____46fafa8922(state, value_466, value_467, value_496)
                                        _stmt_stack[-1].append(value_497)
                                        value_498 = _Cell(value_497)
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = _Cell(value_499)
                                        _stmt_stack[-1].append(value_500)
                                        def value_501():
                                            nonlocal local_t2p_l404_5f22ac6c13_75
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_502 = _Vector([], 0)
                                                    local_t2p_l436_f9299e6a57_502 = _roots.bind(_Cell(value_502))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_504 = _roots.keep(local_t2p_l436_f9299e6a57_502)
                                                value_505 = value_504
                                            return value_505
                                        value_506 = _roots.keep(value_501())
                                        value_507 = _Cell(value_506)
                                        _stmt_stack[-1].append(value_507)
                                        value_508 = _Cell("")
                                        _stmt_stack[-1].append(value_508)
                                        value_509 = _Cell(False)
                                        _stmt_stack[-1].append(value_509)
                                        value_510 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_498, value_500, value_507, value_508, value_509)
                                        _stmt_stack[-1].append(value_510)
                                        raise _Return(value_510)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        pass
                _stmt_stack.append([])
                try:
                    value_511 = local_t2p_l404_5f22ac6c13_75
                    if value_511:
                        _stmt_stack.append([])
                        try:
                            value_512 = _Cell("TypeError")
                            _stmt_stack[-1].append(value_512)
                            value_513 = _Cell(True)
                            _stmt_stack[-1].append(value_513)
                            value_514 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_512, value_513)
                            _stmt_stack[-1].append(value_514)
                            value_515 = _Cell(value_514)
                            _stmt_stack[-1].append(value_515)
                            with _roots.heap.scope_context:
                                try:
                                    value_516 = "Invalid effect"
                                    value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                                    value_518 = _Cell(value_517)
                                    value_519 = _Vector([value_518], 1)
                                    local_t2p_l437_889804e607_519 = _roots.bind(_Cell(value_519))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_521 = _roots.keep(local_t2p_l437_889804e607_519)
                                value_522 = value_521
                            value_523 = _Cell(value_522)
                            _stmt_stack[-1].append(value_523)
                            value_524 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_515, value_523)
                            _stmt_stack[-1].append(value_524)
                            raise _Thrown("_exception_e18b50ad06c684", value_524, True)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_525)
                raise _Return(value_525)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_dd80e02135 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_15_dd80e02135(state, local_t2p_l890_81eec5714b_0, local_t2p_l891_d1382abcb2_1, local_t2p_l892_9fa616feda_2, local_t2p_l893_e4f1de5e53_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_15_dd80e02135"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_dd80e02135, unit_065c0f55de4e, unit_3d0c4d3b503e, unit_46d50e75275d, unit_514c3ba0a3be, unit_51fda80c043a, unit_5af20307eeeb, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac73ed8aef22, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_dd80e02135:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_dd80e02135 = True
    with state._heap.frame(state, (local_t2p_l890_81eec5714b_0, local_t2p_l891_d1382abcb2_1, local_t2p_l892_9fa616feda_2, local_t2p_l893_e4f1de5e53_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l893_e4f1de5e53_3.get()
                        local_t2p_l894_2801a66eb1_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l894_2801a66eb1_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l894_2801a66eb1_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
                    if value_9:
                        value_11 = "anonymous"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l894_2801a66eb1_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l895_a5e669fba9_14 = value_14
                _roots.scopes[-1].append(local_t2p_l895_a5e669fba9_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("disposables")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l896_cb333022e9_18 = value_18
                _roots.scopes[-1].append(local_t2p_l896_cb333022e9_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("disposing")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l897_3dd52b6d85_22 = value_22
                _roots.scopes[-1].append(local_t2p_l897_3dd52b6d85_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("disposalTask")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l898_3a443874b5_26 = value_26
                _roots.scopes[-1].append(local_t2p_l898_3a443874b5_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("dispose")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l899_4fde799f57_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("meta")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l900_89fe1ccc52_34 = value_34
                _roots.scopes[-1].append(local_t2p_l900_89fe1ccc52_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("runner")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l901_5009d65922_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("task")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l902_a41dcfb6d4_42 = value_42
                _roots.scopes[-1].append(local_t2p_l902_a41dcfb6d4_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = _Cell("executing")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l903_d57d2019b6_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = _Cell("resolveSetup")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l904_e7b9d7ae21_50 = value_50
                _roots.scopes[-1].append(local_t2p_l904_e7b9d7ae21_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = _Cell("rejectSetup")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l905_9650a0a178_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = _Cell("setupBarrier")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l906_90092b2cc7_58 = value_58
                _roots.scopes[-1].append(local_t2p_l906_90092b2cc7_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = _Cell("setupFailed")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l907_a3437a993c_62 = _roots.bind(_Cell(value_62))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = _Cell("inFlight")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l908_7db36b2428_66 = value_66
                _roots.scopes[-1].append(local_t2p_l908_7db36b2428_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = _Cell("removeWrapper")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l909_909fbe256a_70 = value_70
                _roots.scopes[-1].append(local_t2p_l909_909fbe256a_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = _Cell("waitForSetup")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(False)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l910_a5cac83124_74 = value_74
                _roots.scopes[-1].append(local_t2p_l910_a5cac83124_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = _Cell("disposeAfter")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(False)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l911_219720eed0_78 = value_78
                _roots.scopes[-1].append(local_t2p_l911_219720eed0_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(False)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l912_0f23a44815_82 = _roots.bind(_Cell(value_82))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = _Cell("wrapper")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                local_t2p_l913_fad8ad5d81_86 = value_86
                _roots.scopes[-1].append(local_t2p_l913_fad8ad5d81_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = _Cell("disposeAsync")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(False)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                local_t2p_l914_cc39e8f058_90 = value_90
                _roots.scopes[-1].append(local_t2p_l914_cc39e8f058_90)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_92 = local_t2p_l891_d1382abcb2_1.get()
                        local_t2p_l915_8f4ac80bf9_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l915_8f4ac80bf9_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l915_8f4ac80bf9_92
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = "assertActive"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l916_39a91f0ae6_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l916_39a91f0ae6_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l915_8f4ac80bf9_92
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l916_39a91f0ae6_99
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_102, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l917_2f1829726b_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l917_2f1829726b_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l917_2f1829726b_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l915_8f4ac80bf9_92
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = local_t2p_l916_39a91f0ae6_99
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    with _roots.heap.scope_context:
                        try:
                            value_113 = _Vector([], 0)
                            local_t2p_l918_0317907e44_113 = _roots.bind(_Cell(value_113))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l918_0317907e44_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_108, value_110, value_112, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l891_d1382abcb2_1.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("state")
                _stmt_stack[-1].append(value_122)
                value_123 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_121, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = 5.0
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_125,))
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_124, value_127)
                value_129 = value_128
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_131)
                if value_132:
                    _stmt_stack.append([])
                    try:
                        value_133 = state.global_vendor_cordis_src_fiber_ts_CordisError_5_16243523ec.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("CordisError")
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_134, value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        with _roots.heap.scope_context:
                            try:
                                value_138 = "INACTIVE_EFFECT"
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                value_140 = _Cell(value_139)
                                value_141 = _Vector([value_140], 1)
                                local_t2p_l919_656cf0cafa_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l919_656cf0cafa_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsConstruct_92536____eb569546dd(state, value_137, value_145)
                        _stmt_stack[-1].append(value_146)
                        raise _Thrown("_exception_e18b50ad06c684", value_146, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_147 = local_t2p_l896_cb333022e9_18
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                with _roots.heap.scope_context:
                    try:
                        value_149 = _Vector([], 0)
                        local_t2p_l920_69fd72e8f7_149 = _roots.bind(_Cell(value_149))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = _roots.keep(local_t2p_l920_69fd72e8f7_149)
                    value_152 = value_151
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_148, value_155)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_157 = local_t2p_l897_3dd52b6d85_22
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = False
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_158, value_161)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_163 = local_t2p_l898_3a443874b5_26
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_164, value_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l899_4fde799f57_30.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("dispose")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(0.0)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(False)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l896_cb333022e9_18
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l897_3dd52b6d85_22
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l898_3a443874b5_26
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                def value_183(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1590_ff469436a1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_184 = capture0.get()
                        value_185 = _Cell(value_184)
                        value_186 = capture1.get()
                        value_187 = _Cell(value_186)
                        value_188 = capture2.get()
                        value_189 = _Cell(value_188)
                        value_190 = capture3.get()
                        value_191 = _Cell(value_190)
                        return value_183(value_185, value_187, value_189, value_191)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1590_ff469436a1, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1590_ff469436a1), (state, capture0, capture1, capture2, capture3,))
                value_192 = _roots.keep(value_183(value_176, value_178, value_180, value_182))
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_170, value_171, value_172, value_173, value_174, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_169, value_195)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_197 = local_t2p_l900_89fe1ccc52_34
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_199 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l921_7b8cf40a5a_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l921_7b8cf40a5a_199)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l921_7b8cf40a5a_199
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("label")
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l895_a5e669fba9_14
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_202, value_203, value_205)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_207 = local_t2p_l921_7b8cf40a5a_199
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell("children")
                        _stmt_stack[-1].append(value_209)
                        with _roots.heap.scope_context:
                            try:
                                value_210 = _Vector([], 0)
                                local_t2p_l922_ec6882db8b_210 = _roots.bind(_Cell(value_210))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_212 = _roots.keep(local_t2p_l922_ec6882db8b_210)
                            value_213 = value_212
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_208, value_209, value_216)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = local_t2p_l921_7b8cf40a5a_199
                    value_219 = value_218
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_198, value_220)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_222 = local_t2p_l901_5009d65922_38.get()
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_224 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l923_8eaca52f49_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_224)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_226 = local_t2p_l923_8eaca52f49_224
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell("execute")
                        _stmt_stack[-1].append(value_228)
                        value_229 = local_t2p_l892_9fa616feda_2.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_227, value_228, value_230)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l923_8eaca52f49_224
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell("epoch")
                        _stmt_stack[-1].append(value_234)
                        value_235 = True
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_235,))
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_233, value_234, value_237)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l923_8eaca52f49_224
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("collect")
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell("collect")
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(1.0)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(False)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(True)
                        _stmt_stack[-1].append(value_246)
                        value_247 = local_t2p_l890_81eec5714b_0.get()
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l891_d1382abcb2_1.get()
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = local_t2p_l896_cb333022e9_18
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = local_t2p_l900_89fe1ccc52_34
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        def value_255(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1653_f4729c88f0(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_256 = capture0.get()
                                value_257 = _Cell(value_256)
                                value_258 = capture1.get()
                                value_259 = _storage._copy_e18b50ad06c684(value_258, True)
                                value_260 = _Cell(value_259)
                                value_261 = capture2.get()
                                value_262 = _Cell(value_261)
                                value_263 = capture3.get()
                                value_264 = _Cell(value_263)
                                return value_255(value_257, value_260, value_262, value_264)
                            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1653_f4729c88f0, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1653_f4729c88f0), (state, capture0, capture1, capture2, capture3,))
                        value_265 = _roots.keep(value_255(value_248, value_250, value_252, value_254))
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_242, value_243, value_244, value_245, value_246, value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_240, value_241, value_268)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_270 = local_t2p_l923_8eaca52f49_224
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_272)
                        value_273 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_274, value_275, value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = _Vector([], 0)
                                local_t2p_l924_90476d8159_281 = _roots.bind(_Cell(value_281))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_283 = _roots.keep(local_t2p_l924_90476d8159_281)
                            value_284 = value_283
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("buildOuterStack")
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(True)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_278, value_280, value_285, value_286, value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefine_35773____cf604130ea(state, value_271, value_272, value_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_291 = local_t2p_l923_8eaca52f49_224
                    value_292 = value_291
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_223, value_293)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_295 = local_t2p_l902_a41dcfb6d4_42
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_296, value_298)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_300 = local_t2p_l903_d57d2019b6_46.get()
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = True
                value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_302,))
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_301, value_304)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_306 = local_t2p_l904_e7b9d7ae21_50
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_307, value_309)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_311 = local_t2p_l905_9650a0a178_54.get()
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_312, value_314)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_316 = local_t2p_l906_90092b2cc7_58
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_317, value_319)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_321 = local_t2p_l907_a3437a993c_62.get()
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = False
                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_323,))
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_325)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_327 = local_t2p_l908_7db36b2428_66
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_328, value_330)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_332 = local_t2p_l909_909fbe256a_70
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell("removeWrapper")
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(0.0)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell("")
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell(False)
                _stmt_stack[-1].append(value_337)
                value_338 = _Cell(True)
                _stmt_stack[-1].append(value_338)
                value_339 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                def value_341(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1708_e93685c1a6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_342 = capture0.get()
                        value_343 = _Cell(value_342)
                        return value_341(value_343)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1708_e93685c1a6, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1708_e93685c1a6), (state, capture0,))
                value_344 = _roots.keep(value_341(value_340))
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_334, value_335, value_336, value_337, value_338, value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_333, value_347)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_349 = local_t2p_l910_a5cac83124_74
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell("waitForSetup")
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(0.0)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell("")
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(False)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(True)
                _stmt_stack[-1].append(value_355)
                value_356 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = local_t2p_l904_e7b9d7ae21_50
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = local_t2p_l905_9650a0a178_54.get()
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = local_t2p_l906_90092b2cc7_58
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                def value_364(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1712_15cee3f7fd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_365 = capture0.get()
                        value_366 = _Cell(value_365)
                        value_367 = capture1.get()
                        value_368 = _Cell(value_367)
                        value_369 = capture2.get()
                        value_370 = _Cell(value_369)
                        value_371 = capture3.get()
                        value_372 = _Cell(value_371)
                        return value_364(value_366, value_368, value_370, value_372)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1712_15cee3f7fd, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1712_15cee3f7fd), (state, capture0, capture1, capture2, capture3,))
                value_373 = _roots.keep(value_364(value_357, value_359, value_361, value_363))
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_351, value_352, value_353, value_354, value_355, value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_350, value_376)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_378 = local_t2p_l911_219720eed0_78
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell("disposeAfter")
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell(1.0)
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell("")
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(False)
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell(True)
                _stmt_stack[-1].append(value_384)
                value_385 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = local_t2p_l899_4fde799f57_30.get()
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                def value_389(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1732_8ec1ca0fe8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_390 = capture0.get()
                        value_391 = _Cell(value_390)
                        value_392 = capture1.get()
                        value_393 = _Cell(value_392)
                        return value_389(value_391, value_393)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1732_8ec1ca0fe8, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1732_8ec1ca0fe8), (state, capture0, capture1,))
                value_394 = _roots.keep(value_389(value_386, value_388))
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_380, value_381, value_382, value_383, value_384, value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_379, value_397)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_399 = local_t2p_l912_0f23a44815_82.get()
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell("finalizeDisposal")
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell(1.0)
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell("")
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell(False)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(True)
                _stmt_stack[-1].append(value_405)
                value_406 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = local_t2p_l908_7db36b2428_66
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                value_410 = local_t2p_l909_909fbe256a_70
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                def value_412(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1755_5c7f9c7f39(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_413 = capture0.get()
                        value_414 = _Cell(value_413)
                        value_415 = capture1.get()
                        value_416 = _Cell(value_415)
                        value_417 = capture2.get()
                        value_418 = _Cell(value_417)
                        return value_412(value_414, value_416, value_418)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1755_5c7f9c7f39, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1755_5c7f9c7f39), (state, capture0, capture1, capture2,))
                value_419 = _roots.keep(value_412(value_407, value_409, value_411))
                value_420 = _Cell(value_419)
                _stmt_stack[-1].append(value_420)
                value_421 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_401, value_402, value_403, value_404, value_405, value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_400, value_422)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_424 = local_t2p_l913_fad8ad5d81_86
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_429)
                value_430 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_427, value_428, value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_434 = _Cell("")
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(0.0)
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell("")
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(False)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell(True)
                        _stmt_stack[-1].append(value_438)
                        value_439 = local_t2p_l890_81eec5714b_0.get()
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = local_t2p_l899_4fde799f57_30.get()
                        _stmt_stack[-1].append(value_441)
                        value_442 = _Cell(value_441)
                        _stmt_stack[-1].append(value_442)
                        value_443 = local_t2p_l901_5009d65922_38.get()
                        _stmt_stack[-1].append(value_443)
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = local_t2p_l902_a41dcfb6d4_42
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = local_t2p_l903_d57d2019b6_46.get()
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = local_t2p_l907_a3437a993c_62.get()
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = local_t2p_l908_7db36b2428_66
                        value_452 = _Cell(value_451)
                        _stmt_stack[-1].append(value_452)
                        value_453 = local_t2p_l910_a5cac83124_74
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = local_t2p_l911_219720eed0_78
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = local_t2p_l912_0f23a44815_82.get()
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        def value_459(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
                            def invoke(argument10, argument11, argument12, argument13):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
                            def clone():
                                value_460 = capture0.get()
                                value_461 = _Cell(value_460)
                                value_462 = capture1.get()
                                value_463 = _Cell(value_462)
                                value_464 = capture2.get()
                                value_465 = _Cell(value_464)
                                value_466 = capture3.get()
                                value_467 = _Cell(value_466)
                                value_468 = capture4.get()
                                value_469 = _Cell(value_468)
                                value_470 = capture5.get()
                                value_471 = _Cell(value_470)
                                value_472 = capture6.get()
                                value_473 = _Cell(value_472)
                                value_474 = capture7.get()
                                value_475 = _Cell(value_474)
                                value_476 = capture8.get()
                                value_477 = _Cell(value_476)
                                value_478 = capture9.get()
                                value_479 = _Cell(value_478)
                                return value_459(value_461, value_463, value_465, value_467, value_469, value_471, value_473, value_475, value_477, value_479)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1808_f8814847bb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
                        value_480 = _roots.keep(value_459(value_440, value_442, value_444, value_446, value_448, value_450, value_452, value_454, value_456, value_458))
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_434, value_435, value_436, value_437, value_438, value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                        _stmt_stack[-1].append(value_484)
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell("symbols")
                        _stmt_stack[-1].append(value_486)
                        value_487 = _Cell("symbols")
                        _stmt_stack[-1].append(value_487)
                        value_488 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_485, value_486, value_487)
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = _Cell("effect")
                        _stmt_stack[-1].append(value_490)
                        value_491 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_489, value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = local_t2p_l900_89fe1ccc52_34
                        value_494 = _Cell(value_493)
                        _stmt_stack[-1].append(value_494)
                        value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _roots.keep(_Vector([value_483, value_492, value_496], 3))
                        local_t2p_l925_62f5dd8f2e_497 = _roots.bind(_Cell(value_497))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_499 = _roots.keep(local_t2p_l925_62f5dd8f2e_497)
                    value_500 = value_499
                value_501 = _Cell(value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell(True)
                _stmt_stack[-1].append(value_503)
                value_504 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_431, value_433, value_501, value_502, value_503)
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell(value_504)
                _stmt_stack[-1].append(value_505)
                value_506 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_425, value_505)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_507 = state.global_vendor_cordis_src_fiber_ts_effectInertia_8a6310a0d7.get()
                        _stmt_stack[-1].append(value_507)
                        value_508 = _Cell(value_507)
                        _stmt_stack[-1].append(value_508)
                        value_509 = _Cell("effectInertia")
                        _stmt_stack[-1].append(value_509)
                        value_510 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_508, value_509)
                        _stmt_stack[-1].append(value_510)
                        local_t2p_l926_b296909323_510 = value_510
                        _roots.scopes[-1].append(local_t2p_l926_b296909323_510)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_512 = local_t2p_l926_b296909323_510
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = "set"
                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_513, value_516)
                        _stmt_stack[-1].append(value_517)
                        local_t2p_l927_7bd715d3ff_517 = value_517
                        _roots.scopes[-1].append(local_t2p_l927_7bd715d3ff_517)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_519 = local_t2p_l926_b296909323_510
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        value_521 = local_t2p_l927_7bd715d3ff_517
                        value_522 = _Cell(value_521)
                        _stmt_stack[-1].append(value_522)
                        value_523 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_520, value_522)
                        _stmt_stack[-1].append(value_523)
                        local_t2p_l928_9ea648a8e3_523 = value_523
                        _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_523)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_525 = local_t2p_l928_9ea648a8e3_523
                    value_526 = _Cell(value_525)
                    _stmt_stack[-1].append(value_526)
                    value_527 = local_t2p_l926_b296909323_510
                    value_528 = _Cell(value_527)
                    _stmt_stack[-1].append(value_528)
                    value_529 = local_t2p_l927_7bd715d3ff_517
                    value_530 = _Cell(value_529)
                    _stmt_stack[-1].append(value_530)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_531 = local_t2p_l913_fad8ad5d81_86
                            value_532 = _Cell(value_531)
                            _stmt_stack[-1].append(value_532)
                            value_533 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_532)
                            _stmt_stack[-1].append(value_533)
                            value_534 = _Cell(value_533)
                            _stmt_stack[-1].append(value_534)
                            value_535 = _Cell("")
                            _stmt_stack[-1].append(value_535)
                            value_536 = _Cell(0.0)
                            _stmt_stack[-1].append(value_536)
                            value_537 = _Cell("")
                            _stmt_stack[-1].append(value_537)
                            value_538 = _Cell(False)
                            _stmt_stack[-1].append(value_538)
                            value_539 = _Cell(True)
                            _stmt_stack[-1].append(value_539)
                            value_540 = local_t2p_l890_81eec5714b_0.get()
                            _stmt_stack[-1].append(value_540)
                            value_541 = _Cell(value_540)
                            _stmt_stack[-1].append(value_541)
                            value_542 = local_t2p_l908_7db36b2428_66
                            value_543 = _Cell(value_542)
                            _stmt_stack[-1].append(value_543)
                            def value_544(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1866_29f1aac9cc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_545 = capture0.get()
                                    value_546 = _Cell(value_545)
                                    value_547 = capture1.get()
                                    value_548 = _Cell(value_547)
                                    return value_544(value_546, value_548)
                                return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1866_29f1aac9cc, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1866_29f1aac9cc), (state, capture0, capture1,))
                            value_549 = _roots.keep(value_544(value_541, value_543))
                            value_550 = _Cell(value_549)
                            _stmt_stack[-1].append(value_550)
                            value_551 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_535, value_536, value_537, value_538, value_539, value_550)
                            _stmt_stack[-1].append(value_551)
                            value_552 = _Cell(value_551)
                            _stmt_stack[-1].append(value_552)
                            value_553 = _roots.keep(_Vector([value_534, value_552], 2))
                            local_t2p_l929_04d031ed53_553 = _roots.bind(_Cell(value_553))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_555 = _roots.keep(local_t2p_l929_04d031ed53_553)
                        value_556 = value_555
                    value_557 = _Cell(value_556)
                    _stmt_stack[-1].append(value_557)
                    value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_526, value_528, value_530, value_557)
                    _stmt_stack[-1].append(value_558)
                    value_559 = value_558
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                _stmt_stack.append([])
                                try:
                                    value_560 = local_t2p_l891_d1382abcb2_1.get()
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _Cell(value_560)
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = _Cell("_disposables")
                                    _stmt_stack[-1].append(value_562)
                                    value_563 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_561, value_562)
                                    _stmt_stack[-1].append(value_563)
                                    local_t2p_l930_8fc8a77fd2_563 = value_563
                                    _roots.scopes[-1].append(local_t2p_l930_8fc8a77fd2_563)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_565 = local_t2p_l930_8fc8a77fd2_563
                                    value_566 = _Cell(value_565)
                                    _stmt_stack[-1].append(value_566)
                                    value_567 = "push"
                                    value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_567,))
                                    _stmt_stack[-1].append(value_568)
                                    value_569 = _Cell(value_568)
                                    _stmt_stack[-1].append(value_569)
                                    value_570 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_566, value_569)
                                    _stmt_stack[-1].append(value_570)
                                    local_t2p_l931_ee078de018_570 = value_570
                                    _roots.scopes[-1].append(local_t2p_l931_ee078de018_570)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_572 = local_t2p_l930_8fc8a77fd2_563
                                    value_573 = _Cell(value_572)
                                    _stmt_stack[-1].append(value_573)
                                    value_574 = local_t2p_l931_ee078de018_570
                                    value_575 = _Cell(value_574)
                                    _stmt_stack[-1].append(value_575)
                                    value_576 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_573, value_575)
                                    _stmt_stack[-1].append(value_576)
                                    local_t2p_l932_91bedf4b7a_576 = value_576
                                    _roots.scopes[-1].append(local_t2p_l932_91bedf4b7a_576)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_578 = local_t2p_l932_91bedf4b7a_576
                                value_579 = _Cell(value_578)
                                _stmt_stack[-1].append(value_579)
                                value_580 = local_t2p_l930_8fc8a77fd2_563
                                value_581 = _Cell(value_580)
                                _stmt_stack[-1].append(value_581)
                                value_582 = local_t2p_l931_ee078de018_570
                                value_583 = _Cell(value_582)
                                _stmt_stack[-1].append(value_583)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_584 = local_t2p_l913_fad8ad5d81_86
                                        value_585 = _Cell(value_584)
                                        _stmt_stack[-1].append(value_585)
                                        value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585)
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = _Cell(value_586)
                                        _stmt_stack[-1].append(value_587)
                                        value_588 = _roots.keep(_Vector([value_587], 1))
                                        local_t2p_l933_33669da8e1_588 = _roots.bind(_Cell(value_588))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_590 = _roots.keep(local_t2p_l933_33669da8e1_588)
                                    value_591 = value_590
                                value_592 = _Cell(value_591)
                                _stmt_stack[-1].append(value_592)
                                value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_579, value_581, value_583, value_592)
                                _stmt_stack[-1].append(value_593)
                                value_594 = value_593
                            local_t2p_l934_aad8be63d6_594 = value_594
                            _roots.scopes[-1].append(local_t2p_l934_aad8be63d6_594)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_596 = local_t2p_l909_909fbe256a_70
                            value_597 = _Cell(value_596)
                            _stmt_stack[-1].append(value_597)
                            value_598 = local_t2p_l934_aad8be63d6_594
                            value_599 = _Cell(value_598)
                            _stmt_stack[-1].append(value_599)
                            value_600 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_597, value_599)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_601 = local_t2p_l934_aad8be63d6_594
                        value_602 = value_601
                    value_603 = _roots.keep(value_602)
            except (_Return, _Thrown) as _stmt_error:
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
                value_604 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_606():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_607 = local_t2p_l891_d1382abcb2_1.get()
                                                    local_t2p_l935_a115a2bb49_607 = value_607
                                                    _roots.scopes[-1].append(local_t2p_l935_a115a2bb49_607)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_609 = local_t2p_l935_a115a2bb49_607
                                                    value_610 = _Cell(value_609)
                                                    _stmt_stack[-1].append(value_610)
                                                    value_611 = "_execute"
                                                    value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_611,))
                                                    _stmt_stack[-1].append(value_612)
                                                    value_613 = _Cell(value_612)
                                                    _stmt_stack[-1].append(value_613)
                                                    value_614 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_610, value_613)
                                                    _stmt_stack[-1].append(value_614)
                                                    local_t2p_l936_06c9f58fca_614 = value_614
                                                    _roots.scopes[-1].append(local_t2p_l936_06c9f58fca_614)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_616 = local_t2p_l935_a115a2bb49_607
                                                    value_617 = _Cell(value_616)
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = local_t2p_l936_06c9f58fca_614
                                                    value_619 = _Cell(value_618)
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_617, value_619)
                                                    _stmt_stack[-1].append(value_620)
                                                    local_t2p_l937_05a72c8605_620 = value_620
                                                    _roots.scopes[-1].append(local_t2p_l937_05a72c8605_620)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_622 = local_t2p_l937_05a72c8605_620
                                                value_623 = _Cell(value_622)
                                                _stmt_stack[-1].append(value_623)
                                                value_624 = local_t2p_l935_a115a2bb49_607
                                                value_625 = _Cell(value_624)
                                                _stmt_stack[-1].append(value_625)
                                                value_626 = local_t2p_l936_06c9f58fca_614
                                                value_627 = _Cell(value_626)
                                                _stmt_stack[-1].append(value_627)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_628 = local_t2p_l901_5009d65922_38.get()
                                                        _stmt_stack[-1].append(value_628)
                                                        value_629 = _Cell(value_628)
                                                        _stmt_stack[-1].append(value_629)
                                                        value_630 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_629)
                                                        _stmt_stack[-1].append(value_630)
                                                        value_631 = _Cell(value_630)
                                                        _stmt_stack[-1].append(value_631)
                                                        value_632 = _roots.keep(_Vector([value_631], 1))
                                                        local_t2p_l938_4acf75f896_632 = _roots.bind(_Cell(value_632))
                                                    value_634 = _roots.keep(local_t2p_l938_4acf75f896_632)
                                                    value_635 = value_634
                                                value_636 = _Cell(value_635)
                                                _stmt_stack[-1].append(value_636)
                                                value_637 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_623, value_625, value_627, value_636)
                                                _stmt_stack[-1].append(value_637)
                                                value_638 = value_637
                                            return value_638
                                        value_639 = _roots.keep(value_606())
                                        local_t2p_l939_cbe7f05893_639 = value_639
                                        _roots.scopes[-1].append(local_t2p_l939_cbe7f05893_639)
                                    _stmt_stack.append([])
                                    try:
                                        value_641 = local_t2p_l902_a41dcfb6d4_42
                                        value_642 = _Cell(value_641)
                                        _stmt_stack[-1].append(value_642)
                                        value_643 = local_t2p_l939_cbe7f05893_639
                                        value_644 = _Cell(value_643)
                                        _stmt_stack[-1].append(value_644)
                                        value_645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_642, value_644)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_646 = local_t2p_l939_cbe7f05893_639
                                    value_647 = value_646
                                value_648 = _roots.keep(value_647)
                    except _Thrown as value_605:
                        if value_605.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l940_d44095e315_648 = _roots.bind(_Cell(value_605.value))
                                _stmt_stack.append([])
                                try:
                                    value_650 = _Cell("cleanup")
                                    _stmt_stack[-1].append(value_650)
                                    value_651 = _Cell(True)
                                    _stmt_stack[-1].append(value_651)
                                    value_652 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_650, value_651)
                                    _stmt_stack[-1].append(value_652)
                                    local_t2p_l941_c4eb588b19_652 = _roots.bind(_Cell(value_652))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                        def value_654():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_655 = False
                                                    value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_655,))
                                                    local_t2p_l942_ac09700e8a_656 = value_656
                                                    _roots.scopes[-1].append(local_t2p_l942_ac09700e8a_656)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_658 = local_t2p_l903_d57d2019b6_46.get()
                                                    _stmt_stack[-1].append(value_658)
                                                    value_659 = _Cell(value_658)
                                                    _stmt_stack[-1].append(value_659)
                                                    value_660 = local_t2p_l942_ac09700e8a_656
                                                    value_661 = _Cell(value_660)
                                                    _stmt_stack[-1].append(value_661)
                                                    value_662 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_659, value_661)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_663 = local_t2p_l942_ac09700e8a_656
                                                value_664 = value_663
                                            return value_664
                                        value_665 = _roots.keep(value_654())
                                        value_666 = value_665
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                        def value_667():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_668 = True
                                                    value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_668,))
                                                    local_t2p_l943_4bfd2f2df0_669 = value_669
                                                    _roots.scopes[-1].append(local_t2p_l943_4bfd2f2df0_669)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_671 = local_t2p_l907_a3437a993c_62.get()
                                                    _stmt_stack[-1].append(value_671)
                                                    value_672 = _Cell(value_671)
                                                    _stmt_stack[-1].append(value_672)
                                                    value_673 = local_t2p_l943_4bfd2f2df0_669
                                                    value_674 = _Cell(value_673)
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_672, value_674)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_676 = local_t2p_l943_4bfd2f2df0_669
                                                value_677 = value_676
                                            return value_677
                                        value_678 = _roots.keep(value_667())
                                        value_679 = value_678
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_680 = local_t2p_l901_5009d65922_38.get()
                                            _stmt_stack[-1].append(value_680)
                                            value_681 = _Cell(value_680)
                                            _stmt_stack[-1].append(value_681)
                                            value_682 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_681)
                                            _stmt_stack[-1].append(value_682)
                                            local_t2p_l944_216d3a158f_682 = _roots.bind(_Cell(value_682))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_684 = "epoch"
                                            value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_684,))
                                            local_t2p_l945_8ae1cd3c16_685 = _roots.bind(_Cell(value_685))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_687():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_688 = False
                                                    value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_688,))
                                                    local_t2p_l946_98d75d0a2a_689 = value_689
                                                    _roots.scopes[-1].append(local_t2p_l946_98d75d0a2a_689)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_691 = local_t2p_l944_216d3a158f_682.get()
                                                    _stmt_stack[-1].append(value_691)
                                                    value_692 = _Cell(value_691)
                                                    _stmt_stack[-1].append(value_692)
                                                    value_693 = local_t2p_l945_8ae1cd3c16_685.get()
                                                    _stmt_stack[-1].append(value_693)
                                                    value_694 = _Cell(value_693)
                                                    _stmt_stack[-1].append(value_694)
                                                    value_695 = local_t2p_l946_98d75d0a2a_689
                                                    value_696 = _Cell(value_695)
                                                    _stmt_stack[-1].append(value_696)
                                                    value_697 = _Cell(True)
                                                    _stmt_stack[-1].append(value_697)
                                                    value_698 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_692, value_694, value_696, value_697)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_699 = local_t2p_l946_98d75d0a2a_689
                                                value_700 = value_699
                                            return value_700
                                        value_701 = _roots.keep(value_687())
                                        value_702 = value_701
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_703 = local_t2p_l941_c4eb588b19_652.get()
                                    _stmt_stack[-1].append(value_703)
                                    value_704 = _Cell(value_703)
                                    _stmt_stack[-1].append(value_704)
                                    value_705 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_705)
                                    value_706 = _Cell(value_705)
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_704, value_706)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_708 = None
                                    try:
                                        try:
                                            def value_710():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_711 = local_t2p_l912_0f23a44815_82.get()
                                                                _stmt_stack[-1].append(value_711)
                                                                value_712 = _Cell(value_711)
                                                                _stmt_stack[-1].append(value_712)
                                                                value_713 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_712)
                                                                _stmt_stack[-1].append(value_713)
                                                                value_714 = _Cell(value_713)
                                                                _stmt_stack[-1].append(value_714)
                                                                value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_715)
                                                                value_716 = _Cell(value_715)
                                                                _stmt_stack[-1].append(value_716)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_717 = local_t2p_l899_4fde799f57_30.get()
                                                                        _stmt_stack[-1].append(value_717)
                                                                        value_718 = _Cell(value_717)
                                                                        _stmt_stack[-1].append(value_718)
                                                                        value_719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_718)
                                                                        _stmt_stack[-1].append(value_719)
                                                                        value_720 = _Cell(value_719)
                                                                        _stmt_stack[-1].append(value_720)
                                                                        value_721 = _roots.keep(_Vector([value_720], 1))
                                                                        local_t2p_l947_dfaeb78d22_721 = _roots.bind(_Cell(value_721))
                                                                    value_723 = _roots.keep(local_t2p_l947_dfaeb78d22_721)
                                                                    value_724 = value_723
                                                                value_725 = _Cell(value_724)
                                                                _stmt_stack[-1].append(value_725)
                                                                value_726 = _Cell("finalizeDisposal")
                                                                _stmt_stack[-1].append(value_726)
                                                                value_727 = _Cell(True)
                                                                _stmt_stack[-1].append(value_727)
                                                                value_728 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_714, value_716, value_725, value_726, value_727)
                                                                _stmt_stack[-1].append(value_728)
                                                                local_t2p_l948_6a49b6293e_728 = value_728
                                                                _roots.scopes[-1].append(local_t2p_l948_6a49b6293e_728)
                                                            with _roots.heap.statement_context:
                                                                value_730 = local_t2p_l941_c4eb588b19_652.get()
                                                                _stmt_stack[-1].append(value_730)
                                                                value_731 = _Cell(value_730)
                                                                _stmt_stack[-1].append(value_731)
                                                                value_732 = local_t2p_l948_6a49b6293e_728
                                                                value_733 = _Cell(value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_731, value_733)
                                                            value_735 = local_t2p_l948_6a49b6293e_728
                                                            value_736 = value_735
                                                        value_737 = _roots.keep(value_736)
                                            value_710()
                                        except _Thrown as value_709:
                                            raise
                                    except BaseException as value_709:
                                        value_708 = value_709
                                    if not isinstance(value_708, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_708):
                                                def value_738():
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_739 = local_t2p_l905_9650a0a178_54.get()
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = _Cell(value_739)
                                                                _stmt_stack[-1].append(value_740)
                                                                value_741 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_740)
                                                                _stmt_stack[-1].append(value_741)
                                                                local_t2p_l949_8b2ab5495f_741 = value_741
                                                                _roots.scopes[-1].append(local_t2p_l949_8b2ab5495f_741)
                                                            value_743 = local_t2p_l949_8b2ab5495f_741
                                                            value_744 = value_743.tag
                                                            value_745 = value_744 == 0
                                                            value_746 = value_745
                                                            if not value_745:
                                                                value_747 = local_t2p_l949_8b2ab5495f_741
                                                                value_748 = value_747.tag
                                                                value_749 = value_748 == 1
                                                                value_746 = value_749
                                                            if value_746:
                                                                value_751 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_751)
                                                                value_750 = value_751
                                                            else:
                                                                value_752 = local_t2p_l949_8b2ab5495f_741
                                                                value_753 = _Cell(value_752)
                                                                _stmt_stack[-1].append(value_753)
                                                                value_754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_754)
                                                                value_755 = _Cell(value_754)
                                                                _stmt_stack[-1].append(value_755)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_756 = local_t2p_l940_d44095e315_648.get()
                                                                        value_757 = _Cell(value_756)
                                                                        value_758 = _Vector([value_757], 1)
                                                                        local_t2p_l950_7de07bd2bf_758 = _roots.bind(_Cell(value_758))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_760 = _roots.keep(local_t2p_l950_7de07bd2bf_758)
                                                                    value_761 = value_760
                                                                value_762 = _Cell(value_761)
                                                                _stmt_stack[-1].append(value_762)
                                                                value_763 = _Cell("rejectSetup")
                                                                _stmt_stack[-1].append(value_763)
                                                                value_764 = _Cell(True)
                                                                _stmt_stack[-1].append(value_764)
                                                                value_765 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_753, value_755, value_762, value_763, value_764)
                                                                _stmt_stack[-1].append(value_765)
                                                                value_750 = value_765
                                                            value_766 = _roots.keep(value_750)
                                                value_738()
                                        except BaseException as value_709:
                                            value_708 = value_709
                                    if value_708 is not None:
                                        raise value_708
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_767 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                            _stmt_stack[-1].append(value_767)
                                            value_768 = _Cell(value_767)
                                            _stmt_stack[-1].append(value_768)
                                            value_769 = _Cell("isObject")
                                            _stmt_stack[-1].append(value_769)
                                            value_770 = _Cell("isObject")
                                            _stmt_stack[-1].append(value_770)
                                            value_771 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_768, value_769, value_770)
                                            _stmt_stack[-1].append(value_771)
                                            value_772 = _Cell(value_771)
                                            _stmt_stack[-1].append(value_772)
                                            value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_773)
                                            value_774 = _Cell(value_773)
                                            _stmt_stack[-1].append(value_774)
                                            def value_775():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_776 = local_t2p_l941_c4eb588b19_652.get()
                                                        _stmt_stack[-1].append(value_776)
                                                        value_777 = _Cell(value_776)
                                                        _stmt_stack[-1].append(value_777)
                                                        value_778 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_777)
                                                        _stmt_stack[-1].append(value_778)
                                                        value_779 = _Cell(value_778)
                                                        _stmt_stack[-1].append(value_779)
                                                        value_780 = _roots.keep(_Vector([value_779], 1))
                                                        local_t2p_l951_11288e5c97_780 = _roots.bind(_Cell(value_780))
                                                    value_782 = _roots.keep(local_t2p_l951_11288e5c97_780)
                                                    value_783 = value_782
                                                return value_783
                                            value_784 = _roots.keep(value_775())
                                            value_785 = _Cell(value_784)
                                            _stmt_stack[-1].append(value_785)
                                            value_786 = _Cell("isObject")
                                            _stmt_stack[-1].append(value_786)
                                            value_787 = _Cell(True)
                                            _stmt_stack[-1].append(value_787)
                                            value_788 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_772, value_774, value_785, value_786, value_787)
                                            _stmt_stack[-1].append(value_788)
                                            local_t2p_l952_472874aa9d_788 = value_788
                                            _roots.scopes[-1].append(local_t2p_l952_472874aa9d_788)
                                        value_790 = local_t2p_l952_472874aa9d_788
                                        value_791 = _Cell(value_790)
                                        _stmt_stack[-1].append(value_791)
                                        value_792 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_791)
                                        if value_792:
                                            value_794 = local_t2p_l941_c4eb588b19_652.get()
                                            _stmt_stack[-1].append(value_794)
                                            value_795 = _Cell(value_794)
                                            _stmt_stack[-1].append(value_795)
                                            value_796 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_795)
                                            _stmt_stack[-1].append(value_796)
                                            value_797 = _Cell(value_796)
                                            _stmt_stack[-1].append(value_797)
                                            value_798 = "then"
                                            value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_798,))
                                            _stmt_stack[-1].append(value_799)
                                            value_800 = _Cell(value_799)
                                            _stmt_stack[-1].append(value_800)
                                            value_801 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIn_392927____734d104ebe(state, value_797, value_800)
                                            value_802 = value_801
                                            value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_802,))
                                            _stmt_stack[-1].append(value_803)
                                            value_793 = value_803
                                        else:
                                            value_804 = local_t2p_l952_472874aa9d_788
                                            value_793 = value_804
                                        value_805 = _roots.keep(value_793)
                                    value_806 = _Cell(value_805)
                                    _stmt_stack[-1].append(value_806)
                                    value_807 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_806)
                                    if value_807:
                                        def value_808():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_809 = local_t2p_l941_c4eb588b19_652.get()
                                                        _stmt_stack[-1].append(value_809)
                                                        value_810 = _Cell(value_809)
                                                        _stmt_stack[-1].append(value_810)
                                                        value_811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_810)
                                                        _stmt_stack[-1].append(value_811)
                                                        local_t2p_l953_200146000a_811 = value_811
                                                        _roots.scopes[-1].append(local_t2p_l953_200146000a_811)
                                                    with _roots.heap.statement_context:
                                                        value_813 = local_t2p_l953_200146000a_811
                                                        value_814 = _Cell(value_813)
                                                        _stmt_stack[-1].append(value_814)
                                                        value_815 = "catch"
                                                        value_816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_815,))
                                                        _stmt_stack[-1].append(value_816)
                                                        value_817 = _Cell(value_816)
                                                        _stmt_stack[-1].append(value_817)
                                                        value_818 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_814, value_817)
                                                        _stmt_stack[-1].append(value_818)
                                                        local_t2p_l954_f29885f9c6_818 = value_818
                                                        _roots.scopes[-1].append(local_t2p_l954_f29885f9c6_818)
                                                    with _roots.heap.statement_context:
                                                        value_820 = local_t2p_l953_200146000a_811
                                                        value_821 = _Cell(value_820)
                                                        _stmt_stack[-1].append(value_821)
                                                        value_822 = local_t2p_l954_f29885f9c6_818
                                                        value_823 = _Cell(value_822)
                                                        _stmt_stack[-1].append(value_823)
                                                        value_824 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_821, value_823)
                                                        _stmt_stack[-1].append(value_824)
                                                        local_t2p_l955_ed4038ec66_824 = value_824
                                                        _roots.scopes[-1].append(local_t2p_l955_ed4038ec66_824)
                                                    value_826 = local_t2p_l955_ed4038ec66_824
                                                    value_827 = _Cell(value_826)
                                                    _stmt_stack[-1].append(value_827)
                                                    value_828 = local_t2p_l953_200146000a_811
                                                    value_829 = _Cell(value_828)
                                                    _stmt_stack[-1].append(value_829)
                                                    value_830 = local_t2p_l954_f29885f9c6_818
                                                    value_831 = _Cell(value_830)
                                                    _stmt_stack[-1].append(value_831)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_832 = _Cell("")
                                                            _stmt_stack[-1].append(value_832)
                                                            value_833 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_833)
                                                            value_834 = _Cell("")
                                                            _stmt_stack[-1].append(value_834)
                                                            value_835 = _Cell(False)
                                                            _stmt_stack[-1].append(value_835)
                                                            value_836 = _Cell(True)
                                                            _stmt_stack[-1].append(value_836)
                                                            value_837 = local_t2p_l890_81eec5714b_0.get()
                                                            _stmt_stack[-1].append(value_837)
                                                            value_838 = _Cell(value_837)
                                                            _stmt_stack[-1].append(value_838)
                                                            value_839 = local_t2p_l891_d1382abcb2_1.get()
                                                            _stmt_stack[-1].append(value_839)
                                                            value_840 = _Cell(value_839)
                                                            _stmt_stack[-1].append(value_840)
                                                            def value_841(capture0, capture1):
                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1932_8423b65b38(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                def clone():
                                                                    value_842 = capture0.get()
                                                                    value_843 = _Cell(value_842)
                                                                    value_844 = capture1.get()
                                                                    value_845 = _storage._copy_e18b50ad06c684(value_844, True)
                                                                    value_846 = _Cell(value_845)
                                                                    return value_841(value_843, value_846)
                                                                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1932_8423b65b38, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1932_8423b65b38), (state, capture0, capture1,))
                                                            value_847 = _roots.keep(value_841(value_838, value_840))
                                                            value_848 = _Cell(value_847)
                                                            _stmt_stack[-1].append(value_848)
                                                            value_849 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_832, value_833, value_834, value_835, value_836, value_848)
                                                            _stmt_stack[-1].append(value_849)
                                                            value_850 = _Cell(value_849)
                                                            _stmt_stack[-1].append(value_850)
                                                            value_851 = _roots.keep(_Vector([value_850], 1))
                                                            local_t2p_l956_b36f784e82_851 = _roots.bind(_Cell(value_851))
                                                        value_853 = _roots.keep(local_t2p_l956_b36f784e82_851)
                                                        value_854 = value_853
                                                    value_855 = _Cell(value_854)
                                                    _stmt_stack[-1].append(value_855)
                                                    value_856 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_827, value_829, value_831, value_855)
                                                    _stmt_stack[-1].append(value_856)
                                                    value_857 = value_856
                                        value_808()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_858 = local_t2p_l940_d44095e315_648.get()
                                    _stmt_stack[-1].append(value_858)
                                    raise _Thrown("_exception_e18b50ad06c684", value_858, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_605:
                    value_604 = value_605
                if not isinstance(value_604, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_604):
                            pass
                    except BaseException as value_605:
                        value_604 = value_605
                if value_604 is not None:
                    raise value_604
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_859 = False
                            value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_859,))
                            local_t2p_l957_c869e195b8_860 = value_860
                            _roots.scopes[-1].append(local_t2p_l957_c869e195b8_860)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_862 = local_t2p_l903_d57d2019b6_46.get()
                            _stmt_stack[-1].append(value_862)
                            value_863 = _Cell(value_862)
                            _stmt_stack[-1].append(value_863)
                            value_864 = local_t2p_l957_c869e195b8_860
                            value_865 = _Cell(value_864)
                            _stmt_stack[-1].append(value_865)
                            value_866 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_863, value_865)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_867 = local_t2p_l957_c869e195b8_860
                        value_868 = value_867
                    value_869 = _roots.keep(value_868)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_870 = local_t2p_l906_90092b2cc7_58
                value_871 = _Cell(value_870)
                _stmt_stack[-1].append(value_871)
                value_872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_871)
                _stmt_stack[-1].append(value_872)
                value_873 = _Cell(value_872)
                _stmt_stack[-1].append(value_873)
                value_874 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_873)
                if value_874:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_875 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_875)
                                        value_876 = _Cell(True)
                                        _stmt_stack[-1].append(value_876)
                                        value_877 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_875, value_876)
                                        _stmt_stack[-1].append(value_877)
                                        local_t2p_l958_98f1915cd5_877 = value_877
                                        _roots.scopes[-1].append(local_t2p_l958_98f1915cd5_877)
                                    with _roots.heap.statement_context:
                                        value_879 = local_t2p_l958_98f1915cd5_877
                                        value_880 = _Cell(value_879)
                                        _stmt_stack[-1].append(value_880)
                                        value_881 = "resolve"
                                        value_882 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_881,))
                                        _stmt_stack[-1].append(value_882)
                                        value_883 = _Cell(value_882)
                                        _stmt_stack[-1].append(value_883)
                                        value_884 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_880, value_883)
                                        _stmt_stack[-1].append(value_884)
                                        local_t2p_l959_2bb5b029e5_884 = value_884
                                        _roots.scopes[-1].append(local_t2p_l959_2bb5b029e5_884)
                                    with _roots.heap.statement_context:
                                        value_886 = local_t2p_l958_98f1915cd5_877
                                        value_887 = _Cell(value_886)
                                        _stmt_stack[-1].append(value_887)
                                        value_888 = local_t2p_l959_2bb5b029e5_884
                                        value_889 = _Cell(value_888)
                                        _stmt_stack[-1].append(value_889)
                                        value_890 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_887, value_889)
                                        _stmt_stack[-1].append(value_890)
                                        local_t2p_l960_822107ecc4_890 = value_890
                                        _roots.scopes[-1].append(local_t2p_l960_822107ecc4_890)
                                    value_892 = local_t2p_l960_822107ecc4_890
                                    value_893 = _Cell(value_892)
                                    _stmt_stack[-1].append(value_893)
                                    value_894 = local_t2p_l958_98f1915cd5_877
                                    value_895 = _Cell(value_894)
                                    _stmt_stack[-1].append(value_895)
                                    value_896 = local_t2p_l959_2bb5b029e5_884
                                    value_897 = _Cell(value_896)
                                    _stmt_stack[-1].append(value_897)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_898 = local_t2p_l902_a41dcfb6d4_42
                                            value_899 = _Cell(value_898)
                                            _stmt_stack[-1].append(value_899)
                                            value_900 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_899)
                                            _stmt_stack[-1].append(value_900)
                                            value_901 = _Cell(value_900)
                                            _stmt_stack[-1].append(value_901)
                                            value_902 = _roots.keep(_Vector([value_901], 1))
                                            local_t2p_l961_2d46d8b4ae_902 = _roots.bind(_Cell(value_902))
                                        value_904 = _roots.keep(local_t2p_l961_2d46d8b4ae_902)
                                        value_905 = value_904
                                    value_906 = _Cell(value_905)
                                    _stmt_stack[-1].append(value_906)
                                    value_907 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_893, value_895, value_897, value_906)
                                    _stmt_stack[-1].append(value_907)
                                    value_908 = value_907
                                local_t2p_l962_0bd80b9ec5_908 = value_908
                                _roots.scopes[-1].append(local_t2p_l962_0bd80b9ec5_908)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_910 = local_t2p_l962_0bd80b9ec5_908
                                value_911 = _Cell(value_910)
                                _stmt_stack[-1].append(value_911)
                                value_912 = "then"
                                value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_912,))
                                _stmt_stack[-1].append(value_913)
                                value_914 = _Cell(value_913)
                                _stmt_stack[-1].append(value_914)
                                value_915 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_911, value_914)
                                _stmt_stack[-1].append(value_915)
                                local_t2p_l963_56f6105e34_915 = value_915
                                _roots.scopes[-1].append(local_t2p_l963_56f6105e34_915)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_917 = local_t2p_l962_0bd80b9ec5_908
                                value_918 = _Cell(value_917)
                                _stmt_stack[-1].append(value_918)
                                value_919 = local_t2p_l963_56f6105e34_915
                                value_920 = _Cell(value_919)
                                _stmt_stack[-1].append(value_920)
                                value_921 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_918, value_920)
                                _stmt_stack[-1].append(value_921)
                                local_t2p_l964_7a71a6f838_921 = value_921
                                _roots.scopes[-1].append(local_t2p_l964_7a71a6f838_921)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_923 = local_t2p_l964_7a71a6f838_921
                            value_924 = _Cell(value_923)
                            _stmt_stack[-1].append(value_924)
                            value_925 = local_t2p_l962_0bd80b9ec5_908
                            value_926 = _Cell(value_925)
                            _stmt_stack[-1].append(value_926)
                            value_927 = local_t2p_l963_56f6105e34_915
                            value_928 = _Cell(value_927)
                            _stmt_stack[-1].append(value_928)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_929 = local_t2p_l904_e7b9d7ae21_50
                                    value_930 = _Cell(value_929)
                                    _stmt_stack[-1].append(value_930)
                                    value_931 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_930)
                                    _stmt_stack[-1].append(value_931)
                                    value_932 = _Cell(value_931)
                                    _stmt_stack[-1].append(value_932)
                                    value_933 = local_t2p_l905_9650a0a178_54.get()
                                    _stmt_stack[-1].append(value_933)
                                    value_934 = _Cell(value_933)
                                    _stmt_stack[-1].append(value_934)
                                    value_935 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_934)
                                    _stmt_stack[-1].append(value_935)
                                    value_936 = _Cell(value_935)
                                    _stmt_stack[-1].append(value_936)
                                    value_937 = _roots.keep(_Vector([value_932, value_936], 2))
                                    local_t2p_l965_1be1a4cd78_937 = _roots.bind(_Cell(value_937))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_939 = _roots.keep(local_t2p_l965_1be1a4cd78_937)
                                value_940 = value_939
                            value_941 = _Cell(value_940)
                            _stmt_stack[-1].append(value_941)
                            value_942 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_924, value_926, value_928, value_941)
                            _stmt_stack[-1].append(value_942)
                            value_943 = value_942
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_944 = local_t2p_l902_a41dcfb6d4_42
                        value_945 = _Cell(value_944)
                        _stmt_stack[-1].append(value_945)
                        value_946 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_945)
                        _stmt_stack[-1].append(value_946)
                        local_t2p_l966_8e3c83d514_946 = value_946
                        _roots.scopes[-1].append(local_t2p_l966_8e3c83d514_946)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_948 = local_t2p_l966_8e3c83d514_946
                    value_949 = value_948.tag
                    value_950 = value_949 == 0
                    value_951 = value_950
                    if not value_950:
                        value_952 = local_t2p_l966_8e3c83d514_946
                        value_953 = value_952.tag
                        value_954 = value_953 == 1
                        value_951 = value_954
                    if value_951:
                        value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_956)
                        value_955 = value_956
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_957 = local_t2p_l966_8e3c83d514_946
                                        local_t2p_l967_d5ebaad8cd_957 = value_957
                                        _roots.scopes[-1].append(local_t2p_l967_d5ebaad8cd_957)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_959 = local_t2p_l967_d5ebaad8cd_957
                                        value_960 = _Cell(value_959)
                                        _stmt_stack[-1].append(value_960)
                                        value_961 = "catch"
                                        value_962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_961,))
                                        _stmt_stack[-1].append(value_962)
                                        value_963 = _Cell(value_962)
                                        _stmt_stack[-1].append(value_963)
                                        value_964 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_960, value_963)
                                        _stmt_stack[-1].append(value_964)
                                        local_t2p_l968_65a52202e9_964 = value_964
                                        _roots.scopes[-1].append(local_t2p_l968_65a52202e9_964)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_966 = local_t2p_l967_d5ebaad8cd_957
                                        value_967 = _Cell(value_966)
                                        _stmt_stack[-1].append(value_967)
                                        value_968 = local_t2p_l968_65a52202e9_964
                                        value_969 = _Cell(value_968)
                                        _stmt_stack[-1].append(value_969)
                                        value_970 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_967, value_969)
                                        _stmt_stack[-1].append(value_970)
                                        local_t2p_l969_1e297a988f_970 = value_970
                                        _roots.scopes[-1].append(local_t2p_l969_1e297a988f_970)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_972 = local_t2p_l969_1e297a988f_970
                                    value_973 = _Cell(value_972)
                                    _stmt_stack[-1].append(value_973)
                                    value_974 = local_t2p_l967_d5ebaad8cd_957
                                    value_975 = _Cell(value_974)
                                    _stmt_stack[-1].append(value_975)
                                    value_976 = local_t2p_l968_65a52202e9_964
                                    value_977 = _Cell(value_976)
                                    _stmt_stack[-1].append(value_977)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_978 = _Cell("")
                                            _stmt_stack[-1].append(value_978)
                                            value_979 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_979)
                                            value_980 = _Cell("")
                                            _stmt_stack[-1].append(value_980)
                                            value_981 = _Cell(False)
                                            _stmt_stack[-1].append(value_981)
                                            value_982 = _Cell(True)
                                            _stmt_stack[-1].append(value_982)
                                            value_983 = local_t2p_l890_81eec5714b_0.get()
                                            _stmt_stack[-1].append(value_983)
                                            value_984 = _Cell(value_983)
                                            _stmt_stack[-1].append(value_984)
                                            value_985 = local_t2p_l899_4fde799f57_30.get()
                                            _stmt_stack[-1].append(value_985)
                                            value_986 = _Cell(value_985)
                                            _stmt_stack[-1].append(value_986)
                                            value_987 = local_t2p_l901_5009d65922_38.get()
                                            _stmt_stack[-1].append(value_987)
                                            value_988 = _Cell(value_987)
                                            _stmt_stack[-1].append(value_988)
                                            value_989 = local_t2p_l912_0f23a44815_82.get()
                                            _stmt_stack[-1].append(value_989)
                                            value_990 = _Cell(value_989)
                                            _stmt_stack[-1].append(value_990)
                                            def value_991(capture0, capture1, capture2, capture3):
                                                def invoke(argument4, argument5, argument6, argument7):
                                                    return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1965_dbae3fb9ce(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                                def clone():
                                                    value_992 = capture0.get()
                                                    value_993 = _Cell(value_992)
                                                    value_994 = capture1.get()
                                                    value_995 = _Cell(value_994)
                                                    value_996 = capture2.get()
                                                    value_997 = _Cell(value_996)
                                                    value_998 = capture3.get()
                                                    value_999 = _Cell(value_998)
                                                    return value_991(value_993, value_995, value_997, value_999)
                                                return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1965_dbae3fb9ce, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1965_dbae3fb9ce), (state, capture0, capture1, capture2, capture3,))
                                            value_1000 = _roots.keep(value_991(value_984, value_986, value_988, value_990))
                                            value_1001 = _Cell(value_1000)
                                            _stmt_stack[-1].append(value_1001)
                                            value_1002 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_978, value_979, value_980, value_981, value_982, value_1001)
                                            _stmt_stack[-1].append(value_1002)
                                            value_1003 = _Cell(value_1002)
                                            _stmt_stack[-1].append(value_1003)
                                            value_1004 = _roots.keep(_Vector([value_1003], 1))
                                            local_t2p_l970_28eefd140d_1004 = _roots.bind(_Cell(value_1004))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1006 = _roots.keep(local_t2p_l970_28eefd140d_1004)
                                        value_1007 = value_1006
                                    value_1008 = _Cell(value_1007)
                                    _stmt_stack[-1].append(value_1008)
                                    value_1009 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_973, value_975, value_977, value_1008)
                                    _stmt_stack[-1].append(value_1009)
                                    value_1010 = value_1009
                                local_t2p_l971_7d5ffef7e2_1010 = value_1010
                                _roots.scopes[-1].append(local_t2p_l971_7d5ffef7e2_1010)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1012 = local_t2p_l971_7d5ffef7e2_1010
                                value_1013 = _Cell(value_1012)
                                _stmt_stack[-1].append(value_1013)
                                value_1014 = "catch"
                                value_1015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1014,))
                                _stmt_stack[-1].append(value_1015)
                                value_1016 = _Cell(value_1015)
                                _stmt_stack[-1].append(value_1016)
                                value_1017 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_1013, value_1016)
                                _stmt_stack[-1].append(value_1017)
                                local_t2p_l972_aad8dd7193_1017 = value_1017
                                _roots.scopes[-1].append(local_t2p_l972_aad8dd7193_1017)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1019 = local_t2p_l971_7d5ffef7e2_1010
                                value_1020 = _Cell(value_1019)
                                _stmt_stack[-1].append(value_1020)
                                value_1021 = local_t2p_l972_aad8dd7193_1017
                                value_1022 = _Cell(value_1021)
                                _stmt_stack[-1].append(value_1022)
                                value_1023 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_1020, value_1022)
                                _stmt_stack[-1].append(value_1023)
                                local_t2p_l973_88efa1536a_1023 = value_1023
                                _roots.scopes[-1].append(local_t2p_l973_88efa1536a_1023)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1025 = local_t2p_l973_88efa1536a_1023
                            value_1026 = _Cell(value_1025)
                            _stmt_stack[-1].append(value_1026)
                            value_1027 = local_t2p_l971_7d5ffef7e2_1010
                            value_1028 = _Cell(value_1027)
                            _stmt_stack[-1].append(value_1028)
                            value_1029 = local_t2p_l972_aad8dd7193_1017
                            value_1030 = _Cell(value_1029)
                            _stmt_stack[-1].append(value_1030)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1031 = _Cell("")
                                    _stmt_stack[-1].append(value_1031)
                                    value_1032 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_1032)
                                    value_1033 = _Cell("")
                                    _stmt_stack[-1].append(value_1033)
                                    value_1034 = _Cell(False)
                                    _stmt_stack[-1].append(value_1034)
                                    value_1035 = _Cell(True)
                                    _stmt_stack[-1].append(value_1035)
                                    value_1036 = local_t2p_l890_81eec5714b_0.get()
                                    _stmt_stack[-1].append(value_1036)
                                    value_1037 = _Cell(value_1036)
                                    _stmt_stack[-1].append(value_1037)
                                    value_1038 = local_t2p_l891_d1382abcb2_1.get()
                                    _stmt_stack[-1].append(value_1038)
                                    value_1039 = _Cell(value_1038)
                                    _stmt_stack[-1].append(value_1039)
                                    def value_1040(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1041 = capture0.get()
                                            value_1042 = _Cell(value_1041)
                                            value_1043 = capture1.get()
                                            value_1044 = _storage._copy_e18b50ad06c684(value_1043, True)
                                            value_1045 = _Cell(value_1044)
                                            return value_1040(value_1042, value_1045)
                                        return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1976_461a0acab7), (state, capture0, capture1,))
                                    value_1046 = _roots.keep(value_1040(value_1037, value_1039))
                                    value_1047 = _Cell(value_1046)
                                    _stmt_stack[-1].append(value_1047)
                                    value_1048 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1031, value_1032, value_1033, value_1034, value_1035, value_1047)
                                    _stmt_stack[-1].append(value_1048)
                                    value_1049 = _Cell(value_1048)
                                    _stmt_stack[-1].append(value_1049)
                                    value_1050 = _roots.keep(_Vector([value_1049], 1))
                                    local_t2p_l974_6c445a6902_1050 = _roots.bind(_Cell(value_1050))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1052 = _roots.keep(local_t2p_l974_6c445a6902_1050)
                                value_1053 = value_1052
                            value_1054 = _Cell(value_1053)
                            _stmt_stack[-1].append(value_1054)
                            value_1055 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_1026, value_1028, value_1030, value_1054)
                            _stmt_stack[-1].append(value_1055)
                            value_1056 = value_1055
                        value_955 = value_1056
                    value_1057 = _roots.keep(value_955)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1058 = local_t2p_l914_cc39e8f058_90
                value_1059 = _Cell(value_1058)
                _stmt_stack[-1].append(value_1059)
                value_1060 = _Cell("disposeAsync")
                _stmt_stack[-1].append(value_1060)
                value_1061 = _Cell(0.0)
                _stmt_stack[-1].append(value_1061)
                value_1062 = _Cell("")
                _stmt_stack[-1].append(value_1062)
                value_1063 = _Cell(False)
                _stmt_stack[-1].append(value_1063)
                value_1064 = _Cell(True)
                _stmt_stack[-1].append(value_1064)
                value_1065 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_1065)
                value_1066 = _Cell(value_1065)
                _stmt_stack[-1].append(value_1066)
                value_1067 = local_t2p_l899_4fde799f57_30.get()
                _stmt_stack[-1].append(value_1067)
                value_1068 = _Cell(value_1067)
                _stmt_stack[-1].append(value_1068)
                value_1069 = local_t2p_l901_5009d65922_38.get()
                _stmt_stack[-1].append(value_1069)
                value_1070 = _Cell(value_1069)
                _stmt_stack[-1].append(value_1070)
                value_1071 = local_t2p_l912_0f23a44815_82.get()
                _stmt_stack[-1].append(value_1071)
                value_1072 = _Cell(value_1071)
                _stmt_stack[-1].append(value_1072)
                def value_1073(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_1982_1787e8d75e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_1074 = capture0.get()
                        value_1075 = _Cell(value_1074)
                        value_1076 = capture1.get()
                        value_1077 = _Cell(value_1076)
                        value_1078 = capture2.get()
                        value_1079 = _Cell(value_1078)
                        value_1080 = capture3.get()
                        value_1081 = _Cell(value_1080)
                        return value_1073(value_1075, value_1077, value_1079, value_1081)
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_1982_1787e8d75e, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_call_1982_1787e8d75e), (state, capture0, capture1, capture2, capture3,))
                value_1082 = _roots.keep(value_1073(value_1066, value_1068, value_1070, value_1072))
                value_1083 = _Cell(value_1082)
                _stmt_stack[-1].append(value_1083)
                value_1084 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_1060, value_1061, value_1062, value_1063, value_1064, value_1083)
                _stmt_stack[-1].append(value_1084)
                value_1085 = _Cell(value_1084)
                _stmt_stack[-1].append(value_1085)
                value_1086 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1059, value_1085)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1087 = local_t2p_l913_fad8ad5d81_86
                        value_1088 = _Cell(value_1087)
                        _stmt_stack[-1].append(value_1088)
                        value_1089 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1088)
                        _stmt_stack[-1].append(value_1089)
                        local_t2p_l975_343ca477a0_1089 = value_1089
                        _roots.scopes[-1].append(local_t2p_l975_343ca477a0_1089)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1091 = "then"
                        value_1092 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1091,))
                        local_t2p_l976_f1addb610b_1092 = value_1092
                        _roots.scopes[-1].append(local_t2p_l976_f1addb610b_1092)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1094 = _Cell("")
                            _stmt_stack[-1].append(value_1094)
                            value_1095 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1095)
                            value_1096 = local_t2p_l902_a41dcfb6d4_42
                            value_1097 = _Cell(value_1096)
                            _stmt_stack[-1].append(value_1097)
                            value_1098 = local_t2p_l914_cc39e8f058_90
                            value_1099 = _Cell(value_1098)
                            _stmt_stack[-1].append(value_1099)
                            value_1100 = local_t2p_l890_81eec5714b_0.get()
                            _stmt_stack[-1].append(value_1100)
                            value_1101 = _Cell(value_1100)
                            _stmt_stack[-1].append(value_1101)
                            def value_1102(capture0, capture1, capture2):
                                def invoke(argument3, argument4):
                                    return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_692d054450(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_1103 = capture0.get()
                                    value_1104 = _Cell(value_1103)
                                    value_1105 = capture1.get()
                                    value_1106 = _Cell(value_1105)
                                    value_1107 = capture2.get()
                                    value_1108 = _Cell(value_1107)
                                    return value_1102(value_1104, value_1106, value_1108)
                                return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_692d054450, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_692d054450), (state, capture0, capture1, capture2,))
                            value_1109 = _roots.keep(value_1102(value_1097, value_1099, value_1101))
                            value_1110 = _Cell(value_1109)
                            _stmt_stack[-1].append(value_1110)
                            value_1111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAsyncFunction_72145____46fafa8922(state, value_1094, value_1095, value_1110)
                            _stmt_stack[-1].append(value_1111)
                            local_t2p_l977_5ddcbbd744_1111 = value_1111
                            _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_1111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1113 = local_t2p_l975_343ca477a0_1089
                            value_1114 = _Cell(value_1113)
                            _stmt_stack[-1].append(value_1114)
                            value_1115 = local_t2p_l976_f1addb610b_1092
                            value_1116 = _Cell(value_1115)
                            _stmt_stack[-1].append(value_1116)
                            value_1117 = local_t2p_l977_5ddcbbd744_1111
                            value_1118 = _Cell(value_1117)
                            _stmt_stack[-1].append(value_1118)
                            value_1119 = _Cell(True)
                            _stmt_stack[-1].append(value_1119)
                            value_1120 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_1114, value_1116, value_1118, value_1119)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1121 = local_t2p_l977_5ddcbbd744_1111
                        value_1122 = value_1121
                    value_1123 = _roots.keep(value_1122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1124 = local_t2p_l913_fad8ad5d81_86
                value_1125 = _Cell(value_1124)
                _stmt_stack[-1].append(value_1125)
                value_1126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1125)
                _stmt_stack[-1].append(value_1126)
                raise _Return(value_1126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1127)
                raise _Return(value_1127)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7(state, local_t2p_l1072_381d99d455_0, local_t2p_l1073_d3f4cd62d8_1, local_t2p_l1074_a84142884e_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7, unit_4d89f1d7a209, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2130_c9eff30ed7 = True
    with state._heap.frame(state, (local_t2p_l1072_381d99d455_0, local_t2p_l1073_d3f4cd62d8_1, local_t2p_l1074_a84142884e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1072_381d99d455_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1073_d3f4cd62d8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1074_a84142884e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_method_21_2e8853ba2d(state, value_5, value_7, value_12)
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

def fn_vendor_cordis_src_fiber_ts_t2p_fn_23925__bdb72535ce(state, local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3, local_t2p_l1169_09211bbcc4_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_23925__bdb72535ce"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_6 = local_t2p_l1166_b1b476dc6f_1.get()
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3, local_t2p_l1169_09211bbcc4_4, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932(state, local_t2p_l1184_b10d0301a2_0, local_t2p_l1185_7b73861719_1, local_t2p_l1186_950a6d2e5f_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932, unit_4d89f1d7a209, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2378_51b9adb932 = True
    with state._heap.frame(state, (local_t2p_l1184_b10d0301a2_0, local_t2p_l1185_7b73861719_1, local_t2p_l1186_950a6d2e5f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1184_b10d0301a2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1185_7b73861719_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1186_950a6d2e5f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c(state, local_t2p_l1189_3bb59b895a_0, local_t2p_l1190_7168b3a1f4_1, local_t2p_l1191_f17017950f_2, local_t2p_l1192_c7aab0fa79_3, local_t2p_l1193_dbd913d0dd_4, local_t2p_l1194_eb8a6869ea_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c, unit_51fda80c043a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c = True
    with state._heap.frame(state, (local_t2p_l1189_3bb59b895a_0, local_t2p_l1190_7168b3a1f4_1, local_t2p_l1191_f17017950f_2, local_t2p_l1192_c7aab0fa79_3, local_t2p_l1193_dbd913d0dd_4, local_t2p_l1194_eb8a6869ea_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1190_7168b3a1f4_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_runner")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1191_f17017950f_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_14, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l1190_7168b3a1f4_1.get()
                                local_t2p_l1195_3eea0226e0_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_24)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_26 = "inertia"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                local_t2p_l1196_a0afc2fcaa_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l1196_a0afc2fcaa_27)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(True)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l1197_7d28133d04_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l1197_7d28133d04_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1195_3eea0226e0_24
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l1196_a0afc2fcaa_27
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1197_7d28133d04_31
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(True)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_34, value_36, value_38, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = local_t2p_l1197_7d28133d04_31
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_44 = local_t2p_l1190_7168b3a1f4_1.get()
                                local_t2p_l1198_5d4ea10ee2_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l1198_5d4ea10ee2_44)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_46 = "inertia"
                                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                local_t2p_l1199_490996e109_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l1199_490996e109_47)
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
                                            value_49 = local_t2p_l1190_7168b3a1f4_1.get()
                                            local_t2p_l1200_450631a926_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l1200_450631a926_49)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_51 = local_t2p_l1200_450631a926_49
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = "_unload"
                                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_52, value_55)
                                            _stmt_stack[-1].append(value_56)
                                            local_t2p_l1201_bfcf2f5176_56 = value_56
                                            _roots.scopes[-1].append(local_t2p_l1201_bfcf2f5176_56)
                                        with _roots.heap.statement_context:
                                            value_58 = local_t2p_l1200_450631a926_49
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = local_t2p_l1201_bfcf2f5176_56
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_59, value_61)
                                            _stmt_stack[-1].append(value_62)
                                            local_t2p_l1202_1dbed34ea7_62 = value_62
                                            _roots.scopes[-1].append(local_t2p_l1202_1dbed34ea7_62)
                                        value_64 = local_t2p_l1202_1dbed34ea7_62
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l1200_450631a926_49
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l1201_bfcf2f5176_56
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        def value_70():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_71 = _Vector([], 0)
                                                    local_t2p_l1203_39f90e2dc3_71 = _roots.bind(_Cell(value_71))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_73 = _roots.keep(local_t2p_l1203_39f90e2dc3_71)
                                                value_74 = value_73
                                            return value_74
                                        value_75 = _roots.keep(value_70())
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_65, value_67, value_69, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = value_77
                                    local_t2p_l1204_5d71d4aaad_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l1204_5d71d4aaad_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l1198_5d4ea10ee2_44
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l1199_490996e109_47
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l1204_5d71d4aaad_78
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(True)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_81, value_83, value_85, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = local_t2p_l1204_5d71d4aaad_78
                                value_89 = value_88
                            value_90 = _roots.keep(value_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = 5.0
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_91,))
                        _roots.operands[0].append(value_92)
                        return value_92
                    finally:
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
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b(state, local_t2p_l1278_68996767a6_0, local_t2p_l1279_3218deda96_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_8aa41e8e3b = True
    with state._heap.frame(state, (local_t2p_l1278_68996767a6_0, local_t2p_l1279_3218deda96_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1279_3218deda96_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("impl_24027")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("dependents")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l1280_d765974cf1_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1280_d765974cf1_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1280_d765974cf1_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "add"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1281_1d37910f04_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1281_1d37910f04_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1280_d765974cf1_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1281_1d37910f04_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1282_a3c76ab328_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1282_a3c76ab328_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l1282_a3c76ab328_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1280_d765974cf1_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1281_1d37910f04_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l1279_3218deda96_1.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_33], 1))
                            local_t2p_l1283_c52587626a_34 = _roots.bind(_Cell(value_34))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l1283_c52587626a_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1279_3218deda96_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1278_68996767a6_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7(state, capture0, _Cell(argument1))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        return value_45(value_47)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7), (state, capture0,))
                value_48 = _roots.keep(value_45(value_44))
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_49)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605(state, local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_b9f50ae605 = True
    with state._heap.frame(state, (local_t2p_l1292_b7f473c893_0, local_t2p_l1293_d1227a5353_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1293_d1227a5353_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_24027")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1293_d1227a5353_1.get()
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
                value_11 = local_t2p_l1293_d1227a5353_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1292_b7f473c893_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_239_939e0547dd(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_239_939e0547dd, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_239_939e0547dd), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7(state, local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7, unit_065c0f55de4e, unit_46d50e75275d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_f60bccfeb7 = True
    with state._heap.frame(state, (local_t2p_l1296_9c730cf0af_0, local_t2p_l1297_92a6578337_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1297_92a6578337_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1297_92a6578337_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l1296_9c730cf0af_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360(state, capture0, _Cell(argument1))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_239_814f618360), (state, capture0,))
                        value_13 = _roots.keep(value_10(value_9))
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l1297_92a6578337_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1296_9c730cf0af_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0):
                            def invoke(argument1):
                                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209(state, capture0, _Cell(argument1))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                return value_20(value_22)
                            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_a385780209), (state, capture0,))
                        value_23 = _roots.keep(value_20(value_19))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923(state, local_t2p_l1361_81e2d0bbaa_0, local_t2p_l1362_19ec6714a5_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923, unit_5af20307eeeb, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_6dd8d3b923 = True
    with state._heap.frame(state, (local_t2p_l1361_81e2d0bbaa_0, local_t2p_l1362_19ec6714a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1362_19ec6714a5_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("impl_25718")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1363_a1cdd80621_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1363_a1cdd80621_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1363_a1cdd80621_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "release"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1364_02d590daf2_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1363_a1cdd80621_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1364_02d590daf2_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1365_b7974e2deb_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l1365_b7974e2deb_19
                    value_22 = value_21.tag
                    value_23 = value_22 == 0
                    value_24 = value_23
                    if not value_23:
                        value_25 = local_t2p_l1365_b7974e2deb_19
                        value_26 = value_25.tag
                        value_27 = value_26 == 1
                        value_24 = value_27
                    if value_24:
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_29)
                        value_28 = value_29
                    else:
                        value_30 = local_t2p_l1365_b7974e2deb_19
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1363_a1cdd80621_6
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l1364_02d590daf2_13
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = _Vector([], 0)
                                local_t2p_l1366_2ccc6e7158_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l1366_2ccc6e7158_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_31, value_33, value_35, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_28 = value_41
                    value_42 = _roots.keep(value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1362_19ec6714a5_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1361_81e2d0bbaa_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0):
                    def invoke(argument1):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_248_92b5ec4151(state, capture0, _Cell(argument1))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        return value_47(value_49)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_248_92b5ec4151, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_248_92b5ec4151), (state, capture0,))
                value_50 = _roots.keep(value_47(value_46))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_51)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_4ee2297090 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_4ee2297090(state, local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1, local_t2p_l1447_d40dc0db3a_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_4ee2297090"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_4ee2297090, unit_5af20307eeeb, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_4ee2297090:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_4ee2297090 = True
    with state._heap.frame(state, (local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1, local_t2p_l1447_d40dc0db3a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1447_d40dc0db3a_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Promise")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1448_57f6fbc394_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1448_57f6fbc394_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1448_57f6fbc394_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "resolve"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1449_bccc8241d6_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1449_bccc8241d6_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1448_57f6fbc394_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1449_bccc8241d6_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1450_b5967a632e_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1450_b5967a632e_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1450_b5967a632e_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1448_57f6fbc394_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1449_bccc8241d6_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l1451_1d76c18c75_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l1451_1d76c18c75_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_24, value_26, value_28, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l1447_d40dc0db3a_2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1445_e3624a5e63_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1446_00fdbe6111_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1):
                    def invoke(argument2):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_253_6e99c0d210(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        return value_44(value_46, value_48)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_253_6e99c0d210, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_253_6e99c0d210), (state, capture0, capture1,))
                value_49 = _roots.keep(value_44(value_41, value_43))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_50)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a9757d43cd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_263_a9757d43cd(state, local_t2p_l1567_78e24b75a8_0, local_t2p_l1568_1f96886123_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_263_a9757d43cd"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a9757d43cd, unit_5af20307eeeb, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a9757d43cd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_a9757d43cd = True
    with state._heap.frame(state, (local_t2p_l1567_78e24b75a8_0, local_t2p_l1568_1f96886123_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1568_1f96886123_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1568_1f96886123_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_error")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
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
                value_13 = local_t2p_l1568_1f96886123_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1567_78e24b75a8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_f1900b4681(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_f1900b4681, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_263_f1900b4681), (state, capture0,))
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
