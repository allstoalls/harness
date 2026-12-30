# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654, unit_7d0fb497d195, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654 = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l142_7614050236_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l144_afba9a0f90_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l145_0cd52f4c23_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea = True
    with state._heap.frame(state, (local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l255_f3b5395029_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l256_f6bd75e590_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246 = True
    with state._heap.frame(state, (local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l265_b22032509d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l266_fee92970db_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85 = True
    with state._heap.frame(state, (local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l307_165bfd6498_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l308_3e54626ab3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, local_t2p_l403_6b35d8057f_5, local_t2p_l404_5f22ac6c13_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d, unit_11ed6c08da3e, unit_514c3ba0a3be, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d = True
    with state._heap.frame(state, (local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, local_t2p_l403_6b35d8057f_5, local_t2p_l404_5f22ac6c13_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l404_5f22ac6c13_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l404_5f22ac6c13_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l398_6356d2a8f4_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l399_3667e9a70a_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l400_502dc902b0_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l401_708029a851_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l402_f15f260e94_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l403_6b35d8057f_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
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
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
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
                        value_45 = local_t2p_l404_5f22ac6c13_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l398_6356d2a8f4_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l399_3667e9a70a_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l400_502dc902b0_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l401_708029a851_3.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l402_f15f260e94_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l403_6b35d8057f_5.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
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
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, local_t2p_l425_ecf64a3b95_5, local_t2p_l426_7af04a8f4d_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265 = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, local_t2p_l425_ecf64a3b95_5, local_t2p_l426_7af04a8f4d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l426_7af04a8f4d_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("result_16087")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l426_7af04a8f4d_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_9, value_10, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l426_7af04a8f4d_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l420_2323411c5e_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l421_8683cd7679_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l422_e0d8907585_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l423_fc274b76e1_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l424_7b20a309d4_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l425_ecf64a3b95_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture3.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_38, value_40, value_42, value_44)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c(state, local_t2p_l480_3616a0eccc_0, local_t2p_l481_b96326ab50_1, local_t2p_l482_951451dd01_2, local_t2p_l483_22f2ebc3d5_3, local_t2p_l484_6f79ce13b2_4, local_t2p_l485_5c45851d91_5, local_t2p_l486_cac44bebe9_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c, unit_514c3ba0a3be, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c = True
    with state._heap.frame(state, (local_t2p_l480_3616a0eccc_0, local_t2p_l481_b96326ab50_1, local_t2p_l482_951451dd01_2, local_t2p_l483_22f2ebc3d5_3, local_t2p_l484_6f79ce13b2_4, local_t2p_l485_5c45851d91_5, local_t2p_l486_cac44bebe9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l482_951451dd01_2.get()
                        local_t2p_l487_b0a398fc1c_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_10 = "error"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l488_78b76163f2_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l488_78b76163f2_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = _Cell("Error")
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(True)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_13, value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = _Vector([], 0)
                                    local_t2p_l489_42336b02b8_17 = _roots.bind(_Cell(value_17))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_19 = _roots.keep(local_t2p_l489_42336b02b8_17)
                                value_20 = value_19
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_16, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l490_58e23165ad_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l490_58e23165ad_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l487_b0a398fc1c_8
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l488_78b76163f2_11
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l490_58e23165ad_22
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_25, value_27, value_29, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = local_t2p_l490_58e23165ad_22
                        value_33 = value_32
                    value_34 = _roots.keep(value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l486_cac44bebe9_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l480_3616a0eccc_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l481_b96326ab50_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l482_951451dd01_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l483_22f2ebc3d5_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l484_6f79ce13b2_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l485_5c45851d91_5.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                        value_57 = _Cell(value_56)
                        value_58 = capture3.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture4.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture5.get()
                        value_63 = _Cell(value_62)
                        return value_49(value_52, value_54, value_57, value_59, value_61, value_63)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_64 = _roots.keep(value_49(value_38, value_40, value_42, value_44, value_46, value_48))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4(state, local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2, local_t2p_l597_1c17ea01e4_3, local_t2p_l598_9c43c683aa_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4, unit_232313f05355, unit_2f3b6f3333d2, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4 = True
    with state._heap.frame(state, (local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2, local_t2p_l597_1c17ea01e4_3, local_t2p_l598_9c43c683aa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("vendor_cordis_src_fiber_ts:4809")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("runDisposable")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l595_702cd2a90c_1.get()
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l599_5709d435a3_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l599_5709d435a3_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("runDisposable")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_25, value_26, value_27)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640(state, local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2, local_t2p_l834_20f6b72b5c_3, local_t2p_l835_11a38ffe53_4, local_t2p_l836_70b0063153_5, local_t2p_l837_b176fe1916_6, local_t2p_l838_d87e7a1018_7, local_t2p_l839_a396722b54_8):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640 = True
    with state._heap.frame(state, (local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2, local_t2p_l834_20f6b72b5c_3, local_t2p_l835_11a38ffe53_4, local_t2p_l836_70b0063153_5, local_t2p_l837_b176fe1916_6, local_t2p_l838_d87e7a1018_7, local_t2p_l839_a396722b54_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l834_20f6b72b5c_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l836_70b0063153_5.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l835_11a38ffe53_4.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = _Vector([], 0)
                                        local_t2p_l840_306f836722_27 = _roots.bind(_Cell(value_27))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_29 = _roots.keep(local_t2p_l840_306f836722_27)
                                    value_30 = value_29
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell("waitForSetup")
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(True)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_31, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _roots.keep(_Vector([value_35], 1))
                                local_t2p_l841_64d3f155f0_36 = _roots.bind(_Cell(value_36))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l841_64d3f155f0_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("disposeAfter")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_40, value_41, value_42)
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
                value_44 = local_t2p_l833_1647a4a6e9_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                if value_48:
                    value_50 = local_t2p_l836_70b0063153_5.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l833_1647a4a6e9_2.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l842_6642327029_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l842_6642327029_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = _Cell("disposeAfter")
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(True)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_53, value_55, value_64, value_65, value_66)
                    _stmt_stack[-1].append(value_67)
                    value_49 = value_67
                else:
                    value_68 = local_t2p_l832_11000a4a39_1.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        try:
                            value_74 = _Vector([], 0)
                            local_t2p_l843_fa5e63dcb0_74 = _roots.bind(_Cell(value_74))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_76 = _roots.keep(local_t2p_l843_fa5e63dcb0_74)
                        value_77 = value_76
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell("dispose")
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(True)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_71, value_73, value_78, value_79, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_49 = value_81
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_82)
                return value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655(state, local_t2p_l844_629c53ca5e_0, local_t2p_l845_203952d32f_1, local_t2p_l846_4f06959680_2, local_t2p_l847_6e7a22aa7c_3, local_t2p_l848_a567c30fd7_4, local_t2p_l849_f06c4e3c00_5, local_t2p_l850_0b696ecda2_6, local_t2p_l851_e0ba5d4a20_7, local_t2p_l852_424eb2d74c_8, local_t2p_l853_a16b08583d_9):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655"
    with state._heap.frame(state, (local_t2p_l844_629c53ca5e_0, local_t2p_l845_203952d32f_1, local_t2p_l846_4f06959680_2, local_t2p_l847_6e7a22aa7c_3, local_t2p_l848_a567c30fd7_4, local_t2p_l849_f06c4e3c00_5, local_t2p_l850_0b696ecda2_6, local_t2p_l851_e0ba5d4a20_7, local_t2p_l852_424eb2d74c_8, local_t2p_l853_a16b08583d_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l844_629c53ca5e_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l845_203952d32f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l846_4f06959680_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l847_6e7a22aa7c_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l848_a567c30fd7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l849_f06c4e3c00_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l853_a16b08583d_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l850_0b696ecda2_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l851_e0ba5d4a20_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2(state, local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, local_t2p_l908_7db36b2428_2, local_t2p_l909_909fbe256a_3, local_t2p_l910_a5cac83124_4, local_t2p_l911_219720eed0_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2, unit_514c3ba0a3be, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2 = True
    with state._heap.frame(state, (local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, local_t2p_l908_7db36b2428_2, local_t2p_l909_909fbe256a_3, local_t2p_l910_a5cac83124_4, local_t2p_l911_219720eed0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l906_90092b2cc7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l907_a3437a993c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l911_219720eed0_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l908_7db36b2428_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l909_909fbe256a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l911_219720eed0_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968(state, local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, local_t2p_l1005_b9cccd6e93_2, local_t2p_l1006_14395d4aad_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968 = True
    with state._heap.frame(state, (local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, local_t2p_l1005_b9cccd6e93_2, local_t2p_l1006_14395d4aad_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1006_14395d4aad_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("onRejected_21505")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1006_14395d4aad_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1006_14395d4aad_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1003_db9667e87b_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1004_c427ada3bf_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1005_b9cccd6e93_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249(state, local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249, unit_a0a667bbea49, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249 = True
    with state._heap.frame(state, (local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1022_a0269abee9_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1023_c295018892_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1024_b77f686448_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1024_b77f686448_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1024_b77f686448_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:21492:21503:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l1023_c295018892_4.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, value_16, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l1024_b77f686448_10
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("@t2:async:21505:21515:parameterInput")
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1023_c295018892_4.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(1.0)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_24, value_25, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1024_b77f686448_10
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("onFulfilled_21492")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("onFulfilled")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_33, value_34, value_35, value_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l1024_b77f686448_10
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("onRejected_21505")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("onRejected")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(True)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_39, value_40, value_41, value_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l1024_b77f686448_10
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l1019_ac9ed1027f_0.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1020_1030a3f7bd_1.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l1021_4bcb4f8976_2.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            def value_52(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_53 = capture0.get()
                                    value_54 = _Cell(value_53)
                                    value_55 = capture1.get()
                                    value_56 = _Cell(value_55)
                                    value_57 = capture2.get()
                                    value_58 = _Cell(value_57)
                                    return value_52(value_54, value_56, value_58)
                                return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410), (state, capture0, capture1, capture2,))
                            value_59 = _roots.keep(value_52(value_47, value_49, value_51))
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_45, value_60)
                            _stmt_stack[-1].append(value_61)
                            raise _Return(value_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1025_d9659c70bd_61 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l1024_b77f686448_10
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l1025_d9659c70bd_61.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_64, value_66)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l1024_b77f686448_10
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    raise _Return(value_70)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320(state, local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320 = True
    with state._heap.frame(state, (local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1141_7fa8b14fcb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("isDisposed")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                if value_8:
                    try:
                        value_9 = 4.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l1141_7fa8b14fcb_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_error")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    try:
                        value_17 = 3.0
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l1141_7fa8b14fcb_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("_runner")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("epoch")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("INACTIVE")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_31)
                value_33 = not (value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                if value_37:
                    try:
                        value_38 = 2.0
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                        _roots.operands[0].append(value_39)
                        return value_39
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
            try:
                value_40 = 0.0
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                _roots.operands[0].append(value_41)
                return value_41
            finally:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562(state, local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562 = True
    with state._heap.frame(state, (local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("impl")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1194_eb8a6869ea_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1194_eb8a6869ea_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("ctx")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("reflect")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1195_3eea0226e0_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1195_3eea0226e0_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "_getImpl"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1196_a0afc2fcaa_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1196_a0afc2fcaa_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l1195_3eea0226e0_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1196_a0afc2fcaa_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l1197_7d28133d04_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l1197_7d28133d04_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l1197_7d28133d04_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1195_3eea0226e0_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l1196_a0afc2fcaa_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l1193_dbd913d0dd_2.get()
                            value_38 = _Cell(value_37)
                            value_39 = True
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_38, value_41], 2)
                            local_t2p_l1198_5d4ea10ee2_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l1198_5d4ea10ee2_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1194_eb8a6869ea_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                value_56 = not (value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("_store")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l1193_dbd913d0dd_2.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(True)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_65, value_67, value_68)
                        value_70 = value_69
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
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
                value_72 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l1194_eb8a6869ea_6.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("check")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l1199_490996e109_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l1199_490996e109_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l1199_490996e109_79
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                if value_83:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_85 = local_t2p_l1194_eb8a6869ea_6.get()
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell("check")
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            local_t2p_l1200_450631a926_90 = value_90
                                            _roots.scopes[-1].append(local_t2p_l1200_450631a926_90)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_92 = local_t2p_l1200_450631a926_90
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = "call"
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l1201_bfcf2f5176_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l1201_bfcf2f5176_97)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_99 = local_t2p_l1200_450631a926_90
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l1201_bfcf2f5176_97
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                            _stmt_stack[-1].append(value_103)
                                            local_t2p_l1202_1dbed34ea7_103 = value_103
                                            _roots.scopes[-1].append(local_t2p_l1202_1dbed34ea7_103)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = local_t2p_l1202_1dbed34ea7_103
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l1200_450631a926_90
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l1201_bfcf2f5176_97
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        def value_111():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_112 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell("getTraceable")
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell("getTraceable")
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_113, value_114, value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_120 = local_t2p_l1192_c7aab0fa79_1.get()
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = _Cell(value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = _Cell("ctx")
                                                            _stmt_stack[-1].append(value_122)
                                                            value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = _Cell(value_123)
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = local_t2p_l1194_eb8a6869ea_6.get()
                                                            _stmt_stack[-1].append(value_125)
                                                            value_126 = _Cell(value_125)
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                                            _stmt_stack[-1].append(value_127)
                                                            value_128 = _Cell(value_127)
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = _Cell("value")
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = _roots.keep(_Vector([value_124, value_131], 2))
                                                            local_t2p_l1203_39f90e2dc3_132 = _roots.bind(_Cell(value_132))
                                                        value_134 = _roots.keep(local_t2p_l1203_39f90e2dc3_132)
                                                        value_135 = value_134
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell("getTraceable")
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell(True)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_136, value_137, value_138)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _roots.keep(_Vector([value_140], 1))
                                                    local_t2p_l1204_5d71d4aaad_141 = _roots.bind(_Cell(value_141))
                                                value_143 = _roots.keep(local_t2p_l1204_5d71d4aaad_141)
                                                value_144 = value_143
                                            return value_144
                                        value_145 = _roots.keep(value_111())
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = value_147
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_149)
                                    value_151 = not (value_150)
                                    value_152 = value_151
                                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                                    _stmt_stack[-1].append(value_153)
                                    value_84 = value_153
                                else:
                                    value_154 = local_t2p_l1199_490996e109_79
                                    value_84 = value_154
                                value_155 = _roots.keep(value_84)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                            if value_157:
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l1192_c7aab0fa79_1.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell("_store")
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_159, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l1193_dbd913d0dd_2.get()
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(True)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_162, value_164, value_165)
                                    value_167 = value_166
                                    value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                                    _stmt_stack[-1].append(value_168)
                                    raise _Return(value_168)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_73:
                        if value_73.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1205_51ff5ca962_168 = _roots.bind(_Cell(value_73.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_170 = local_t2p_l1194_eb8a6869ea_6.get()
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = _Cell(value_170)
                                            _stmt_stack[-1].append(value_171)
                                            value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                                            _stmt_stack[-1].append(value_172)
                                            value_173 = _Cell(value_172)
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = _Cell("ctx")
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = _Cell("logger")
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_176, value_177)
                                            _stmt_stack[-1].append(value_178)
                                            local_t2p_l1206_497353d60a_178 = value_178
                                            _roots.scopes[-1].append(local_t2p_l1206_497353d60a_178)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_180 = local_t2p_l1206_497353d60a_178
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = "error"
                                            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = _Cell(value_183)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_181, value_184)
                                            _stmt_stack[-1].append(value_185)
                                            local_t2p_l1207_58134b0d4f_185 = value_185
                                            _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_185)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_187 = local_t2p_l1206_497353d60a_178
                                            value_188 = _Cell(value_187)
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = local_t2p_l1207_58134b0d4f_185
                                            value_190 = _Cell(value_189)
                                            _stmt_stack[-1].append(value_190)
                                            value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_188, value_190)
                                            _stmt_stack[-1].append(value_191)
                                            local_t2p_l1208_bb5100fe78_191 = value_191
                                            _roots.scopes[-1].append(local_t2p_l1208_bb5100fe78_191)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_193 = local_t2p_l1208_bb5100fe78_191
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l1206_497353d60a_178
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = local_t2p_l1207_58134b0d4f_185
                                        value_198 = _Cell(value_197)
                                        _stmt_stack[-1].append(value_198)
                                        def value_199():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_200 = local_t2p_l1205_51ff5ca962_168.get()
                                                    value_201 = _Cell(value_200)
                                                    value_202 = _Vector([value_201], 1)
                                                    local_t2p_l1209_2e2e786e38_202 = _roots.bind(_Cell(value_202))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_204 = _roots.keep(local_t2p_l1209_2e2e786e38_202)
                                                value_205 = value_204
                                            return value_205
                                        value_206 = _roots.keep(value_199())
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_194, value_196, value_198, value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = value_208
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_210 = local_t2p_l1192_c7aab0fa79_1.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell("_store")
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_211, value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = local_t2p_l1193_dbd913d0dd_2.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(True)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_214, value_216, value_217)
                                    value_219 = value_218
                                    value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_219,))
                                    _stmt_stack[-1].append(value_220)
                                    raise _Return(value_220)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_73:
                    value_72 = value_73
                if not isinstance(value_72, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_72):
                            pass
                    except BaseException as value_73:
                        value_72 = value_73
                if value_72 is not None:
                    raise value_72
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l1192_c7aab0fa79_1.get()
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("_store")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l1210_f2562269ef_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1210_f2562269ef_224)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_226 = local_t2p_l1193_dbd913d0dd_2.get()
                        local_t2p_l1211_2004cbb1f3_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l1211_2004cbb1f3_226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_228 = local_t2p_l1194_eb8a6869ea_6.get()
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                            _stmt_stack[-1].append(value_230)
                            local_t2p_l1212_1a9f128058_230 = value_230
                            _roots.scopes[-1].append(local_t2p_l1212_1a9f128058_230)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_232 = local_t2p_l1210_f2562269ef_224
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l1211_2004cbb1f3_226
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l1212_1a9f128058_230
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(True)
                            _stmt_stack[-1].append(value_238)
                            value_239 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_233, value_235, value_237, value_238)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_240 = local_t2p_l1212_1a9f128058_230
                        value_241 = value_240
                    value_242 = _roots.keep(value_241)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_243)
                raise _Return(value_243)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1(state, local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1 = True
    with state._heap.frame(state, (local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1426_ff7fc8d328_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1425_1dcc05f7da_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_4, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb(state, local_t2p_l1437_9a268fad33_0, local_t2p_l1438_abc0c0ef06_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb, unit_514c3ba0a3be, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb = True
    with state._heap.frame(state, (local_t2p_l1437_9a268fad33_0, local_t2p_l1438_abc0c0ef06_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1438_abc0c0ef06_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1438_abc0c0ef06_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l1437_9a268fad33_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557(state, capture0, _Cell(argument1))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557), (state, capture0,))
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
                        value_16 = local_t2p_l1438_abc0c0ef06_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1437_9a268fad33_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0):
                            def invoke(argument1):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802(state, capture0, _Cell(argument1))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                return value_20(value_22)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682(state, local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682 = True
    with state._heap.frame(state, (local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1463_1d138152f1_1.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64 = True
    with state._heap.frame(state, (local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1492_348720cefc_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1493_3e03d262cd_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1493_3e03d262cd_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "committed"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l1494_94e871ed7a_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_8)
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
                            local_t2p_l1495_4f1b626b35_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1495_4f1b626b35_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1493_3e03d262cd_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1494_94e871ed7a_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1495_4f1b626b35_12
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
                        value_22 = local_t2p_l1495_4f1b626b35_12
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
                value_25 = local_t2p_l1492_348720cefc_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1491_dd7adf9f24_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a(state, local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a, unit_46d50e75275d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a = True
    with state._heap.frame(state, (local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1524_0d5aecad37_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_27854")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("impl")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1524_0d5aecad37_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1523_60ece38d42_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678(state, local_t2p_l1525_6ce5f32d6a_0, local_t2p_l1526_ae5860fdbb_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678 = True
    with state._heap.frame(state, (local_t2p_l1525_6ce5f32d6a_0, local_t2p_l1526_ae5860fdbb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1526_ae5860fdbb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1526_ae5860fdbb_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        def value_10(capture0):
                            def invoke(argument1):
                                return fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a(state, capture0, _Cell(argument1))
                            def clone():
                                value_11 = capture0.get()
                                value_12 = _Cell(value_11)
                                return value_10(value_12)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a), (state, capture0,))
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
                        value_16 = local_t2p_l1526_ae5860fdbb_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0):
                            def invoke(argument1):
                                return fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64(state, capture0, _Cell(argument1))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                return value_20(value_22)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc(state, local_t2p_l1563_0b31a137e5_0, local_t2p_l1564_e5776ec7dd_1, local_t2p_l1565_1c867710b4_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc = True
    with state._heap.frame(state, (local_t2p_l1563_0b31a137e5_0, local_t2p_l1564_e5776ec7dd_1, local_t2p_l1565_1c867710b4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1565_1c867710b4_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1565_1c867710b4_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1563_0b31a137e5_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1564_e5776ec7dd_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_14(value_17, value_19)
                    return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5), (state, capture0, capture1,))
                value_20 = _roots.keep(value_14(value_11, value_13))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a(state, local_t2p_l1572_4daf635c62_0, local_t2p_l1573_d074ebd4a5_1, local_t2p_l1574_538c9becae_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a, unit_232313f05355, unit_2f3b6f3333d2, unit_8bbb157562b1, unit_a28d0c353178, unit_ce1b27041777, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a = True
    with state._heap.frame(state, (local_t2p_l1572_4daf635c62_0, local_t2p_l1573_d074ebd4a5_1, local_t2p_l1574_538c9becae_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1574_538c9becae_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("vendor_cordis_src_fiber_ts:4809")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("runDisposable")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1572_4daf635c62_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_22], 1))
                        local_t2p_l1575_20a0f2bf0e_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1575_20a0f2bf0e_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("runDisposable")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1574_538c9becae_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1572_4daf635c62_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1573_d074ebd4a5_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0, capture1):
                    def invoke(argument2):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _Cell(value_42)
                        return value_39(value_41, value_43)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab), (state, capture0, capture1,))
                value_44 = _roots.keep(value_39(value_36, value_38))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_45)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d(state, local_t2p_l1774_3bfeff7585_0, local_t2p_l1775_97ccce7152_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d, unit_4d00454b338b, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d = True
    with state._heap.frame(state, (local_t2p_l1774_3bfeff7585_0, local_t2p_l1775_97ccce7152_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1775_97ccce7152_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("fiber_28889")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1776_f2ca7f733e_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1776_f2ca7f733e_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1776_f2ca7f733e_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "_refresh"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1777_47f7a2cd25_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1777_47f7a2cd25_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1776_f2ca7f733e_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1777_47f7a2cd25_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1778_85a84d4ab1_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1778_85a84d4ab1_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l1778_85a84d4ab1_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1776_f2ca7f733e_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1777_47f7a2cd25_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l1779_f7c40e9cf6_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l1779_f7c40e9cf6_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1775_97ccce7152_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1774_3bfeff7585_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3(state, capture0, _Cell(argument1))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _Cell(value_39)
                        return value_38(value_40)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3), (state, capture0,))
                value_41 = _roots.keep(value_38(value_37))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc(state, local_t2p_l2081_91e746e817_0, local_t2p_l2082_b133ec412f_1, local_t2p_l2083_eb28528119_2, local_t2p_l2084_d8c24e59da_3, local_t2p_l2085_1636a98ccb_4, local_t2p_l2086_1afdb1e639_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc, unit_51fda80c043a, unit_7d0fb497d195, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc = True
    with state._heap.frame(state, (local_t2p_l2081_91e746e817_0, local_t2p_l2082_b133ec412f_1, local_t2p_l2083_eb28528119_2, local_t2p_l2084_d8c24e59da_3, local_t2p_l2085_1636a98ccb_4, local_t2p_l2086_1afdb1e639_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2083_eb28528119_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("fibers")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2087_7ab6240dc0_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2087_7ab6240dc0_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2087_7ab6240dc0_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "add"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2088_c9c74dd12a_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2087_7ab6240dc0_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2088_c9c74dd12a_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2089_45b0b1a2e8_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2089_45b0b1a2e8_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2087_7ab6240dc0_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2088_c9c74dd12a_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l2082_b133ec412f_1.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l2090_40d09093cb_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2090_40d09093cb_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_37)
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
            _stmt_stack.append([])
            try:
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(0.0)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2082_b133ec412f_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2083_eb28528119_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2081_91e746e817_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture2.get()
                        value_56 = _Cell(value_55)
                        return value_48(value_51, value_54, value_56)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54), (state, capture0, capture1, capture2,))
                value_57 = _roots.keep(value_48(value_43, value_45, value_47))
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_40, value_41, value_58)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0(state, local_t2p_l2108_9e66f3446d_0, local_t2p_l2109_5d405c40ec_1, local_t2p_l2110_cc7109ba0f_2, local_t2p_l2111_6ade49251f_3, local_t2p_l2112_efb6af0976_4, local_t2p_l2113_72e716c4eb_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0, unit_c5fed1039dd5, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0 = True
    with state._heap.frame(state, (local_t2p_l2108_9e66f3446d_0, local_t2p_l2109_5d405c40ec_1, local_t2p_l2110_cc7109ba0f_2, local_t2p_l2111_6ade49251f_3, local_t2p_l2112_efb6af0976_4, local_t2p_l2113_72e716c4eb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2108_9e66f3446d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2109_5d405c40ec_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2113_72e716c4eb_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2110_cc7109ba0f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2111_6ade49251f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2113_72e716c4eb_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4(state, local_t2p_l2118_3a811a72ad_0, local_t2p_l2119_d25c22f72e_1, local_t2p_l2120_0c71126b93_2, local_t2p_l2121_c76f1d3870_3, local_t2p_l2122_6c96736bc2_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4, unit_514c3ba0a3be
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4 = True
    with state._heap.frame(state, (local_t2p_l2118_3a811a72ad_0, local_t2p_l2119_d25c22f72e_1, local_t2p_l2120_0c71126b93_2, local_t2p_l2121_c76f1d3870_3, local_t2p_l2122_6c96736bc2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2118_3a811a72ad_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2122_6c96736bc2_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2119_d25c22f72e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2120_0c71126b93_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae = False
def fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae"
    global _linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_INACTIVE_6974_919570faae = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("INACTIVE")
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
