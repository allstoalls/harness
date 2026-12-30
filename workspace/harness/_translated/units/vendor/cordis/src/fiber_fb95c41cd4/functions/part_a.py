# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654"
    if not _by_value:
        local_t2p_l142_7614050236_0 = local_t2p_l142_7614050236_0._value if not local_t2p_l142_7614050236_0._state else local_t2p_l142_7614050236_0.get()
        local_t2p_l143_6d81c35155_1 = local_t2p_l143_6d81c35155_1._value if not local_t2p_l143_6d81c35155_1._state else local_t2p_l143_6d81c35155_1.get()
        local_t2p_l144_afba9a0f90_2 = local_t2p_l144_afba9a0f90_2._value if not local_t2p_l144_afba9a0f90_2._state else local_t2p_l144_afba9a0f90_2.get()
        local_t2p_l145_0cd52f4c23_3 = local_t2p_l145_0cd52f4c23_3._value if not local_t2p_l145_0cd52f4c23_3._state else local_t2p_l145_0cd52f4c23_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654, unit_51fda80c043a, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654 = True
    try:
        value_5 = local_t2p_l142_7614050236_0
        value_6 = local_t2p_l144_afba9a0f90_2
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l143_6d81c35155_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l145_0cd52f4c23_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40(state, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1275_023c7078ea = True
    try:
        value_4 = local_t2p_l255_f3b5395029_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l256_f6bd75e590_1
        value_7 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_method_12_386b81aa7a(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1307_dab9a5e246 = True
    try:
        value_4 = local_t2p_l265_b22032509d_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l266_fee92970db_1
        value_7 = unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_method_13_0e06393ccc(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85(state, local_t2p_l307_165bfd6498_0, local_t2p_l308_3e54626ab3_1, local_t2p_l309_1a90556cb8_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85"
    if not _by_value:
        local_t2p_l307_165bfd6498_0 = local_t2p_l307_165bfd6498_0._value if not local_t2p_l307_165bfd6498_0._state else local_t2p_l307_165bfd6498_0.get()
        local_t2p_l308_3e54626ab3_1 = local_t2p_l308_3e54626ab3_1._value if not local_t2p_l308_3e54626ab3_1._state else local_t2p_l308_3e54626ab3_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1388_87dc84ac85 = True
    try:
        value_4 = local_t2p_l307_165bfd6498_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l308_3e54626ab3_1
        value_7 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_method_13_6803d3a54a(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, local_t2p_l403_6b35d8057f_5, local_t2p_l404_5f22ac6c13_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
        local_t2p_l400_502dc902b0_2 = local_t2p_l400_502dc902b0_2._value if not local_t2p_l400_502dc902b0_2._state else local_t2p_l400_502dc902b0_2.get()
        local_t2p_l401_708029a851_3 = local_t2p_l401_708029a851_3._value if not local_t2p_l401_708029a851_3._state else local_t2p_l401_708029a851_3.get()
        local_t2p_l402_f15f260e94_4 = local_t2p_l402_f15f260e94_4._value if not local_t2p_l402_f15f260e94_4._state else local_t2p_l402_f15f260e94_4.get()
        local_t2p_l403_6b35d8057f_5 = local_t2p_l403_6b35d8057f_5._value if not local_t2p_l403_6b35d8057f_5._state else local_t2p_l403_6b35d8057f_5.get()
        local_t2p_l404_5f22ac6c13_6 = local_t2p_l404_5f22ac6c13_6._value if not local_t2p_l404_5f22ac6c13_6._state else local_t2p_l404_5f22ac6c13_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d, unit_11ed6c08da3e, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_71da4b215d = True
    try:
        value_8 = local_t2p_l404_5f22ac6c13_6
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = local_t2p_l404_5f22ac6c13_6
            value_12 = local_t2p_l398_6356d2a8f4_0
            value_13 = _Cell(value_12)
            value_14 = local_t2p_l399_3667e9a70a_1
            value_15 = _Cell(value_14)
            value_16 = local_t2p_l400_502dc902b0_2
            value_17 = _Cell(value_16)
            value_18 = local_t2p_l401_708029a851_3
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l402_f15f260e94_4
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l403_6b35d8057f_5
            value_23 = _Cell(value_22)
            def value_24(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6):
                    return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                def clone():
                    value_25 = capture0._value if not capture0._state else capture0.get()
                    value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                    value_27 = _Cell(value_26)
                    value_28 = capture1._value if not capture1._state else capture1.get()
                    value_29 = _Cell(value_28)
                    value_30 = capture2._value if not capture2._state else capture2.get()
                    value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                    value_32 = _Cell(value_31)
                    value_33 = capture3._value if not capture3._state else capture3.get()
                    value_34 = _Cell(value_33)
                    value_35 = capture4._value if not capture4._state else capture4.get()
                    value_36 = _Cell(value_35)
                    value_37 = capture5._value if not capture5._state else capture5.get()
                    value_38 = _Cell(value_37)
                    return value_24(value_27, value_29, value_32, value_34, value_36, value_38)
                return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_39 = value_24(value_13, value_15, value_17, value_19, value_21, value_23)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_39, True)
        else:
            value_41 = local_t2p_l404_5f22ac6c13_6
            value_42 = local_t2p_l398_6356d2a8f4_0
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l399_3667e9a70a_1
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l400_502dc902b0_2
            value_47 = _Cell(value_46)
            value_48 = local_t2p_l401_708029a851_3
            value_49 = _Cell(value_48)
            value_50 = local_t2p_l402_f15f260e94_4
            value_51 = _Cell(value_50)
            value_52 = local_t2p_l403_6b35d8057f_5
            value_53 = _Cell(value_52)
            def value_54(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                def clone():
                    value_55 = capture0._value if not capture0._state else capture0.get()
                    value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                    value_57 = _Cell(value_56)
                    value_58 = capture1._value if not capture1._state else capture1.get()
                    value_59 = _Cell(value_58)
                    value_60 = capture2._value if not capture2._state else capture2.get()
                    value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                    value_62 = _Cell(value_61)
                    value_63 = capture3._value if not capture3._state else capture3.get()
                    value_64 = _Cell(value_63)
                    value_65 = capture4._value if not capture4._state else capture4.get()
                    value_66 = _Cell(value_65)
                    value_67 = capture5._value if not capture5._state else capture5.get()
                    value_68 = _Cell(value_67)
                    return value_54(value_57, value_59, value_62, value_64, value_66, value_68)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_69 = value_54(value_43, value_45, value_47, value_49, value_51, value_53)
            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_69, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, local_t2p_l425_ecf64a3b95_5, local_t2p_l426_7af04a8f4d_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265"
    if not _by_value:
        local_t2p_l420_2323411c5e_0 = local_t2p_l420_2323411c5e_0._value if not local_t2p_l420_2323411c5e_0._state else local_t2p_l420_2323411c5e_0.get()
        local_t2p_l421_8683cd7679_1 = local_t2p_l421_8683cd7679_1._value if not local_t2p_l421_8683cd7679_1._state else local_t2p_l421_8683cd7679_1.get()
        local_t2p_l422_e0d8907585_2 = local_t2p_l422_e0d8907585_2._value if not local_t2p_l422_e0d8907585_2._state else local_t2p_l422_e0d8907585_2.get()
        local_t2p_l423_fc274b76e1_3 = local_t2p_l423_fc274b76e1_3._value if not local_t2p_l423_fc274b76e1_3._state else local_t2p_l423_fc274b76e1_3.get()
        local_t2p_l424_7b20a309d4_4 = local_t2p_l424_7b20a309d4_4._value if not local_t2p_l424_7b20a309d4_4._state else local_t2p_l424_7b20a309d4_4.get()
        local_t2p_l425_ecf64a3b95_5 = local_t2p_l425_ecf64a3b95_5._value if not local_t2p_l425_ecf64a3b95_5._state else local_t2p_l425_ecf64a3b95_5.get()
        local_t2p_l426_7af04a8f4d_6 = local_t2p_l426_7af04a8f4d_6._value if not local_t2p_l426_7af04a8f4d_6._state else local_t2p_l426_7af04a8f4d_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265 = True
    try:
        value_8 = local_t2p_l426_7af04a8f4d_6
        value_9 = local_t2p_l426_7af04a8f4d_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9, True)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_8, "result_16087", value_10, True)
        value_12 = local_t2p_l426_7af04a8f4d_6
        value_13 = local_t2p_l420_2323411c5e_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l421_8683cd7679_1
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l422_e0d8907585_2
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l423_fc274b76e1_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l424_7b20a309d4_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l425_ecf64a3b95_5
        value_24 = _Cell(value_23)
        def value_25(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                value_31 = capture2._value if not capture2._state else capture2.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                value_34 = capture3._value if not capture3._state else capture3.get()
                value_35 = _Cell(value_34)
                value_36 = capture4._value if not capture4._state else capture4.get()
                value_37 = _Cell(value_36)
                value_38 = capture5._value if not capture5._state else capture5.get()
                value_39 = _Cell(value_38)
                return value_25(value_28, value_30, value_33, value_35, value_37, value_39)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_b9b8d29cf0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_40 = value_25(value_14, value_16, value_18, value_20, value_22, value_24)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c(state, local_t2p_l480_3616a0eccc_0, local_t2p_l481_b96326ab50_1, local_t2p_l482_951451dd01_2, local_t2p_l483_22f2ebc3d5_3, local_t2p_l484_6f79ce13b2_4, local_t2p_l485_5c45851d91_5, local_t2p_l486_cac44bebe9_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c"
    if not _by_value:
        local_t2p_l480_3616a0eccc_0 = local_t2p_l480_3616a0eccc_0._value if not local_t2p_l480_3616a0eccc_0._state else local_t2p_l480_3616a0eccc_0.get()
        local_t2p_l481_b96326ab50_1 = local_t2p_l481_b96326ab50_1._value if not local_t2p_l481_b96326ab50_1._state else local_t2p_l481_b96326ab50_1.get()
        local_t2p_l482_951451dd01_2 = local_t2p_l482_951451dd01_2._value if not local_t2p_l482_951451dd01_2._state else local_t2p_l482_951451dd01_2.get()
        local_t2p_l483_22f2ebc3d5_3 = local_t2p_l483_22f2ebc3d5_3._value if not local_t2p_l483_22f2ebc3d5_3._state else local_t2p_l483_22f2ebc3d5_3.get()
        local_t2p_l484_6f79ce13b2_4 = local_t2p_l484_6f79ce13b2_4._value if not local_t2p_l484_6f79ce13b2_4._state else local_t2p_l484_6f79ce13b2_4.get()
        local_t2p_l485_5c45851d91_5 = local_t2p_l485_5c45851d91_5._value if not local_t2p_l485_5c45851d91_5._state else local_t2p_l485_5c45851d91_5.get()
        local_t2p_l486_cac44bebe9_6 = local_t2p_l486_cac44bebe9_6._value if not local_t2p_l486_cac44bebe9_6._state else local_t2p_l486_cac44bebe9_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_6003cfc35c = True
    try:
        value_8 = local_t2p_l482_951451dd01_2
        local_t2p_l487_b0a398fc1c_8 = value_8
        value_10 = "error"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        local_t2p_l488_78b76163f2_11 = value_11
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_14 = _Vector([], 0)
        local_t2p_l489_42336b02b8_14 = _Cell(value_14)
        value_16 = local_t2p_l489_42336b02b8_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_13, value_17, True)
        local_t2p_l490_58e23165ad_18 = value_18
        value_20 = local_t2p_l487_b0a398fc1c_8
        value_21 = local_t2p_l488_78b76163f2_11
        value_22 = local_t2p_l490_58e23165ad_18
        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_21, value_22, True, True)
        value_24 = local_t2p_l490_58e23165ad_18
        value_25 = value_24
        value_26 = value_25
        value_27 = local_t2p_l486_cac44bebe9_6
        value_28 = local_t2p_l480_3616a0eccc_0
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l481_b96326ab50_1
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l482_951451dd01_2
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l483_22f2ebc3d5_3
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l484_6f79ce13b2_4
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l485_5c45851d91_5
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _Cell(value_44)
                value_46 = capture2._value if not capture2._state else capture2.get()
                value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                value_48 = _Cell(value_47)
                value_49 = capture3._value if not capture3._state else capture3.get()
                value_50 = _Cell(value_49)
                value_51 = capture4._value if not capture4._state else capture4.get()
                value_52 = _Cell(value_51)
                value_53 = capture5._value if not capture5._state else capture5.get()
                value_54 = _Cell(value_53)
                return value_40(value_43, value_45, value_48, value_50, value_52, value_54)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_a6ed8ccf86), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_55 = value_40(value_29, value_31, value_33, value_35, value_37, value_39)
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_55, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4(state, local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2, local_t2p_l597_1c17ea01e4_3, local_t2p_l598_9c43c683aa_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4"
    if not _by_value:
        local_t2p_l595_702cd2a90c_1 = local_t2p_l595_702cd2a90c_1._value if not local_t2p_l595_702cd2a90c_1._state else local_t2p_l595_702cd2a90c_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4, unit_2f3b6f3333d2, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17653__efc08edff4 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_fiber_ts:4809", "runDisposable", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l595_702cd2a90c_1
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l599_5709d435a3_12 = _Cell(value_12)
        value_14 = local_t2p_l599_5709d435a3_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "runDisposable", True, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640(state, local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2, local_t2p_l834_20f6b72b5c_3, local_t2p_l835_11a38ffe53_4, local_t2p_l836_70b0063153_5, local_t2p_l837_b176fe1916_6, local_t2p_l838_d87e7a1018_7, local_t2p_l839_a396722b54_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640"
    if not _by_value:
        local_t2p_l832_11000a4a39_1 = local_t2p_l832_11000a4a39_1._value if not local_t2p_l832_11000a4a39_1._state else local_t2p_l832_11000a4a39_1.get()
        local_t2p_l833_1647a4a6e9_2 = local_t2p_l833_1647a4a6e9_2._value if not local_t2p_l833_1647a4a6e9_2._state else local_t2p_l833_1647a4a6e9_2.get()
        local_t2p_l834_20f6b72b5c_3 = local_t2p_l834_20f6b72b5c_3._value if not local_t2p_l834_20f6b72b5c_3._state else local_t2p_l834_20f6b72b5c_3.get()
        local_t2p_l835_11a38ffe53_4 = local_t2p_l835_11a38ffe53_4._value if not local_t2p_l835_11a38ffe53_4._state else local_t2p_l835_11a38ffe53_4.get()
        local_t2p_l836_70b0063153_5 = local_t2p_l836_70b0063153_5._value if not local_t2p_l836_70b0063153_5._state else local_t2p_l836_70b0063153_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640 = True
    try:
        value_10 = local_t2p_l834_20f6b72b5c_3
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l836_70b0063153_5
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = local_t2p_l835_11a38ffe53_4
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = _Vector([], 0)
            local_t2p_l840_306f836722_19 = _Cell(value_19)
            value_21 = local_t2p_l840_306f836722_19
            value_22 = value_21
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_22, "waitForSetup", True, True)
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_24], 1)
            local_t2p_l841_64d3f155f0_25 = _Cell(value_25)
            value_27 = local_t2p_l841_64d3f155f0_25
            value_28 = value_27
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_28, "disposeAfter", True, True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l833_1647a4a6e9_2
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_34 = local_t2p_l836_70b0063153_5
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_37 = local_t2p_l833_1647a4a6e9_2
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_39], 1)
            local_t2p_l842_6642327029_40 = _Cell(value_40)
            value_42 = local_t2p_l842_6642327029_40
            value_43 = value_42
            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_43, "disposeAfter", True, True)
            value_33 = value_44
        else:
            value_45 = local_t2p_l832_11000a4a39_1
            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_48 = _Vector([], 0)
            local_t2p_l843_fa5e63dcb0_48 = _Cell(value_48)
            value_50 = local_t2p_l843_fa5e63dcb0_48
            value_51 = value_50
            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_46, value_47, value_51, "dispose", True, True)
            value_33 = value_52
        return value_33
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655(state, local_t2p_l844_629c53ca5e_0, local_t2p_l845_203952d32f_1, local_t2p_l846_4f06959680_2, local_t2p_l847_6e7a22aa7c_3, local_t2p_l848_a567c30fd7_4, local_t2p_l849_f06c4e3c00_5, local_t2p_l850_0b696ecda2_6, local_t2p_l851_e0ba5d4a20_7, local_t2p_l852_424eb2d74c_8, local_t2p_l853_a16b08583d_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655"
    if not _by_value:
        local_t2p_l844_629c53ca5e_0 = local_t2p_l844_629c53ca5e_0._value if not local_t2p_l844_629c53ca5e_0._state else local_t2p_l844_629c53ca5e_0.get()
        local_t2p_l845_203952d32f_1 = local_t2p_l845_203952d32f_1._value if not local_t2p_l845_203952d32f_1._state else local_t2p_l845_203952d32f_1.get()
        local_t2p_l846_4f06959680_2 = local_t2p_l846_4f06959680_2._value if not local_t2p_l846_4f06959680_2._state else local_t2p_l846_4f06959680_2.get()
        local_t2p_l847_6e7a22aa7c_3 = local_t2p_l847_6e7a22aa7c_3._value if not local_t2p_l847_6e7a22aa7c_3._state else local_t2p_l847_6e7a22aa7c_3.get()
        local_t2p_l848_a567c30fd7_4 = local_t2p_l848_a567c30fd7_4._value if not local_t2p_l848_a567c30fd7_4._state else local_t2p_l848_a567c30fd7_4.get()
        local_t2p_l849_f06c4e3c00_5 = local_t2p_l849_f06c4e3c00_5._value if not local_t2p_l849_f06c4e3c00_5._state else local_t2p_l849_f06c4e3c00_5.get()
        local_t2p_l850_0b696ecda2_6 = local_t2p_l850_0b696ecda2_6._value if not local_t2p_l850_0b696ecda2_6._state else local_t2p_l850_0b696ecda2_6.get()
        local_t2p_l851_e0ba5d4a20_7 = local_t2p_l851_e0ba5d4a20_7._value if not local_t2p_l851_e0ba5d4a20_7._state else local_t2p_l851_e0ba5d4a20_7.get()
        local_t2p_l853_a16b08583d_9 = local_t2p_l853_a16b08583d_9._value if not local_t2p_l853_a16b08583d_9._state else local_t2p_l853_a16b08583d_9.get()
    try:
        value_11 = local_t2p_l844_629c53ca5e_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l845_203952d32f_1
        value_14 = local_t2p_l846_4f06959680_2
        value_15 = local_t2p_l847_6e7a22aa7c_3
        value_16 = local_t2p_l848_a567c30fd7_4
        value_17 = local_t2p_l849_f06c4e3c00_5
        value_18 = local_t2p_l853_a16b08583d_9
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l850_0b696ecda2_6
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l851_e0ba5d4a20_7
        value_23 = _Cell(value_22)
        value_24 = fn_vendor_cordis_src_fiber_ts_t2p_fn_19980__e36c0a1640(state, value_12, value_13, value_14, value_15, value_16, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2(state, local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, local_t2p_l908_7db36b2428_2, local_t2p_l909_909fbe256a_3, local_t2p_l910_a5cac83124_4, local_t2p_l911_219720eed0_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2"
    if not _by_value:
        local_t2p_l906_90092b2cc7_0 = local_t2p_l906_90092b2cc7_0._value if not local_t2p_l906_90092b2cc7_0._state else local_t2p_l906_90092b2cc7_0.get()
        local_t2p_l907_a3437a993c_1 = local_t2p_l907_a3437a993c_1._value if not local_t2p_l907_a3437a993c_1._state else local_t2p_l907_a3437a993c_1.get()
        local_t2p_l908_7db36b2428_2 = local_t2p_l908_7db36b2428_2._value if not local_t2p_l908_7db36b2428_2._state else local_t2p_l908_7db36b2428_2.get()
        local_t2p_l909_909fbe256a_3 = local_t2p_l909_909fbe256a_3._value if not local_t2p_l909_909fbe256a_3._state else local_t2p_l909_909fbe256a_3.get()
        local_t2p_l911_219720eed0_5 = local_t2p_l911_219720eed0_5._value if not local_t2p_l911_219720eed0_5._state else local_t2p_l911_219720eed0_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2, unit_514c3ba0a3be, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2 = True
    try:
        value_7 = local_t2p_l906_90092b2cc7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l907_a3437a993c_1
        value_10 = local_t2p_l911_219720eed0_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l908_7db36b2428_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l909_909fbe256a_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l911_219720eed0_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_fn_20855__f2ce05bff8(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968(state, local_t2p_l1003_db9667e87b_0, local_t2p_l1004_c427ada3bf_1, local_t2p_l1005_b9cccd6e93_2, local_t2p_l1006_14395d4aad_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968"
    if not _by_value:
        local_t2p_l1003_db9667e87b_0 = local_t2p_l1003_db9667e87b_0._value if not local_t2p_l1003_db9667e87b_0._state else local_t2p_l1003_db9667e87b_0.get()
        local_t2p_l1004_c427ada3bf_1 = local_t2p_l1004_c427ada3bf_1._value if not local_t2p_l1004_c427ada3bf_1._state else local_t2p_l1004_c427ada3bf_1.get()
        local_t2p_l1005_b9cccd6e93_2 = local_t2p_l1005_b9cccd6e93_2._value if not local_t2p_l1005_b9cccd6e93_2._state else local_t2p_l1005_b9cccd6e93_2.get()
        local_t2p_l1006_14395d4aad_3 = local_t2p_l1006_14395d4aad_3._value if not local_t2p_l1006_14395d4aad_3._state else local_t2p_l1006_14395d4aad_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_90d4387968 = True
    try:
        value_5 = local_t2p_l1006_14395d4aad_3
        value_6 = local_t2p_l1006_14395d4aad_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "onRejected_21505", value_7, True)
        value_9 = local_t2p_l1006_14395d4aad_3
        value_10 = local_t2p_l1003_db9667e87b_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1004_c427ada3bf_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1005_b9cccd6e93_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_16(value_18, value_20, value_22)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_214_61d26ce14b), (state, capture0, capture1, capture2,))
        value_23 = value_16(value_11, value_13, value_15)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249(state, local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1, local_t2p_l1021_4bcb4f8976_2, local_t2p_l1022_a0269abee9_3, local_t2p_l1023_c295018892_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249"
    if not _by_value:
        local_t2p_l1019_ac9ed1027f_0 = local_t2p_l1019_ac9ed1027f_0._value if not local_t2p_l1019_ac9ed1027f_0._state else local_t2p_l1019_ac9ed1027f_0.get()
        local_t2p_l1020_1030a3f7bd_1 = local_t2p_l1020_1030a3f7bd_1._value if not local_t2p_l1020_1030a3f7bd_1._state else local_t2p_l1020_1030a3f7bd_1.get()
        local_t2p_l1021_4bcb4f8976_2 = local_t2p_l1021_4bcb4f8976_2._value if not local_t2p_l1021_4bcb4f8976_2._state else local_t2p_l1021_4bcb4f8976_2.get()
        local_t2p_l1022_a0269abee9_3 = local_t2p_l1022_a0269abee9_3._value if not local_t2p_l1022_a0269abee9_3._state else local_t2p_l1022_a0269abee9_3.get()
        local_t2p_l1023_c295018892_4 = local_t2p_l1023_c295018892_4._value if not local_t2p_l1023_c295018892_4._state else local_t2p_l1023_c295018892_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249, unit_51fda80c043a, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249 = True
    try:
        value_6 = local_t2p_l1022_a0269abee9_3
        value_7 = local_t2p_l1023_c295018892_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_7, True)
        local_t2p_l1024_b77f686448_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l1024_b77f686448_8
                value_13 = local_t2p_l1023_c295018892_4
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_12, "@t2:async:21492:21503:parameterInput", value_14, True)
                value_16 = local_t2p_l1024_b77f686448_8
                value_17 = local_t2p_l1023_c295018892_4
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_16, "@t2:async:21505:21515:parameterInput", value_18, True)
                value_20 = local_t2p_l1024_b77f686448_8
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, "onFulfilled_21492", "onFulfilled", True, True)
                value_22 = local_t2p_l1024_b77f686448_8
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "onRejected_21505", "onRejected", True, True)
                value_24 = local_t2p_l1024_b77f686448_8
                value_25 = local_t2p_l1019_ac9ed1027f_0
                value_26 = _Cell(value_25)
                value_27 = local_t2p_l1020_1030a3f7bd_1
                value_28 = _Cell(value_27)
                value_29 = local_t2p_l1021_4bcb4f8976_2
                value_30 = _Cell(value_29)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1._value if not capture1._state else capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2._value if not capture2._state else capture2.get()
                        value_37 = _Cell(value_36)
                        return value_31(value_33, value_35, value_37)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410), (state, capture0, capture1, capture2,))
                value_38 = value_31(value_26, value_28, value_30)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_24, value_38, True)
                raise _Return(value_39)
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1025_d9659c70bd_39 = _Cell(value_11.value)
                    value_41 = local_t2p_l1024_b77f686448_8
                    value_42 = local_t2p_l1025_d9659c70bd_39._value if not local_t2p_l1025_d9659c70bd_39._state else local_t2p_l1025_d9659c70bd_39.get()
                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_41, value_42, True)
                    value_44 = local_t2p_l1024_b77f686448_8
                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_44, True)
                    raise _Return(value_45)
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
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320(state, local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320"
    if not _by_value:
        local_t2p_l1141_7fa8b14fcb_1 = local_t2p_l1141_7fa8b14fcb_1._value if not local_t2p_l1141_7fa8b14fcb_1._state else local_t2p_l1141_7fa8b14fcb_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320, unit_a3f5c78ce292, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320 = True
    try:
        value_3 = local_t2p_l1141_7fa8b14fcb_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "isDisposed", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = 4.0
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
            return value_7
        else:
            pass
        value_8 = local_t2p_l1141_7fa8b14fcb_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "_error", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = 3.0
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
            return value_12
        else:
            pass
        value_13 = local_t2p_l1141_7fa8b14fcb_1
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "_runner", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "epoch", True)
        value_16 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, "INACTIVE", True)
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_17, True)
        value_19 = not (value_18)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = 2.0
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            return value_24
        else:
            pass
        value_25 = 0.0
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562(state, local_t2p_l1191_f17017950f_0, local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562"
    if not _by_value:
        local_t2p_l1192_c7aab0fa79_1 = local_t2p_l1192_c7aab0fa79_1._value if not local_t2p_l1192_c7aab0fa79_1._state else local_t2p_l1192_c7aab0fa79_1.get()
        local_t2p_l1193_dbd913d0dd_2 = local_t2p_l1193_dbd913d0dd_2._value if not local_t2p_l1193_dbd913d0dd_2._state else local_t2p_l1193_dbd913d0dd_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", False, True)
        local_t2p_l1194_eb8a6869ea_4 = value_4
        value_6 = local_t2p_l1194_eb8a6869ea_4
        value_7 = local_t2p_l1192_c7aab0fa79_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "reflect", True)
        local_t2p_l1195_3eea0226e0_9 = value_9
        value_11 = local_t2p_l1195_3eea0226e0_9
        value_12 = "_getImpl"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1196_a0afc2fcaa_14 = value_14
        value_16 = local_t2p_l1195_3eea0226e0_9
        value_17 = local_t2p_l1196_a0afc2fcaa_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1197_7d28133d04_18 = value_18
        value_20 = local_t2p_l1197_7d28133d04_18
        value_21 = local_t2p_l1195_3eea0226e0_9
        value_22 = local_t2p_l1196_a0afc2fcaa_14
        value_23 = local_t2p_l1193_dbd913d0dd_2
        value_24 = _Cell(value_23)
        value_25 = True
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_24, value_27], 2)
        local_t2p_l1198_5d4ea10ee2_28 = _Cell(value_28)
        value_30 = local_t2p_l1198_5d4ea10ee2_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_31, True)
        value_33 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_33, True)
        value_35 = local_t2p_l1194_eb8a6869ea_4
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        value_38 = not (value_37)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = local_t2p_l1192_c7aab0fa79_1
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "_store", True)
            value_44 = local_t2p_l1193_dbd913d0dd_2
            value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_43, value_44, True, True)
            value_46 = value_45
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
            raise _Return(value_47)
        else:
            pass
        value_48 = None
        try:
            try:
                value_50 = local_t2p_l1194_eb8a6869ea_4
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "check", True)
                local_t2p_l1199_490996e109_52 = value_52
                value_54 = local_t2p_l1199_490996e109_52
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
                if value_55:
                    value_57 = local_t2p_l1194_eb8a6869ea_4
                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
                    value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "check", True)
                    local_t2p_l1200_450631a926_59 = value_59
                    value_61 = local_t2p_l1200_450631a926_59
                    value_62 = "call"
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
                    local_t2p_l1201_bfcf2f5176_64 = value_64
                    value_66 = local_t2p_l1200_450631a926_59
                    value_67 = local_t2p_l1201_bfcf2f5176_64
                    value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
                    local_t2p_l1202_1dbed34ea7_68 = value_68
                    value_70 = local_t2p_l1202_1dbed34ea7_68
                    value_71 = local_t2p_l1200_450631a926_59
                    value_72 = local_t2p_l1201_bfcf2f5176_64
                    def value_73():
                        nonlocal local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2
                        value_74 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                        value_74 = value_74._value if not value_74._state else value_74.get()
                        value_75 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_74, "getTraceable", "getTraceable", True)
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_77 = local_t2p_l1192_c7aab0fa79_1
                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "ctx", True)
                        value_79 = _Cell(value_78)
                        value_80 = local_t2p_l1194_eb8a6869ea_4
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "value", True)
                        value_83 = _Cell(value_82)
                        value_84 = _Vector([value_79, value_83], 2)
                        local_t2p_l1203_39f90e2dc3_84 = _Cell(value_84)
                        value_86 = local_t2p_l1203_39f90e2dc3_84
                        value_87 = value_86
                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_75, value_76, value_87, "getTraceable", True, True)
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_89], 1)
                        local_t2p_l1204_5d71d4aaad_90 = _Cell(value_90)
                        value_92 = local_t2p_l1204_5d71d4aaad_90
                        value_93 = value_92
                        return value_93
                    value_94 = value_73()
                    value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_94, True)
                    value_96 = value_95
                    value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96, True)
                    value_98 = not (value_97)
                    value_99 = value_98
                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                    value_56 = value_100
                else:
                    value_101 = local_t2p_l1199_490996e109_52
                    value_56 = value_101
                value_102 = value_56
                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102, True)
                if value_103:
                    value_104 = local_t2p_l1192_c7aab0fa79_1
                    value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "_store", True)
                    value_106 = local_t2p_l1193_dbd913d0dd_2
                    value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_105, value_106, True, True)
                    value_108 = value_107
                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                    raise _Return(value_109)
                else:
                    pass
            except _Thrown as value_49:
                if value_49.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1205_51ff5ca962_109 = _Cell(value_49.value)
                    value_111 = local_t2p_l1194_eb8a6869ea_4
                    value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
                    value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_112, "ctx", True)
                    value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_113, "logger", True)
                    local_t2p_l1206_497353d60a_114 = value_114
                    value_116 = local_t2p_l1206_497353d60a_114
                    value_117 = "error"
                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                    value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_118, True)
                    local_t2p_l1207_58134b0d4f_119 = value_119
                    value_121 = local_t2p_l1206_497353d60a_114
                    value_122 = local_t2p_l1207_58134b0d4f_119
                    value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_121, value_122, True)
                    local_t2p_l1208_bb5100fe78_123 = value_123
                    value_125 = local_t2p_l1208_bb5100fe78_123
                    value_126 = local_t2p_l1206_497353d60a_114
                    value_127 = local_t2p_l1207_58134b0d4f_119
                    def value_128():
                        nonlocal local_t2p_l1192_c7aab0fa79_1, local_t2p_l1193_dbd913d0dd_2
                        value_129 = local_t2p_l1205_51ff5ca962_109._value if not local_t2p_l1205_51ff5ca962_109._state else local_t2p_l1205_51ff5ca962_109.get()
                        value_130 = _Cell(value_129)
                        value_131 = _Vector([value_130], 1)
                        local_t2p_l1209_2e2e786e38_131 = _Cell(value_131)
                        value_133 = local_t2p_l1209_2e2e786e38_131
                        value_134 = value_133
                        return value_134
                    value_135 = value_128()
                    value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_125, value_126, value_127, value_135, True)
                    value_137 = value_136
                    value_138 = local_t2p_l1192_c7aab0fa79_1
                    value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "_store", True)
                    value_140 = local_t2p_l1193_dbd913d0dd_2
                    value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_139, value_140, True, True)
                    value_142 = value_141
                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                    raise _Return(value_143)
                else:
                    raise
        except BaseException as value_49:
            value_48 = value_49
        if not isinstance(value_48, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_48):
                    pass
            except BaseException as value_49:
                value_48 = value_49
        if value_48 is not None:
            raise value_48
        value_144 = local_t2p_l1192_c7aab0fa79_1
        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "_store", True)
        local_t2p_l1210_f2562269ef_145 = value_145
        value_147 = local_t2p_l1193_dbd913d0dd_2
        local_t2p_l1211_2004cbb1f3_147 = value_147
        value_149 = local_t2p_l1194_eb8a6869ea_4
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
        local_t2p_l1212_1a9f128058_150 = value_150
        value_152 = local_t2p_l1210_f2562269ef_145
        value_153 = local_t2p_l1211_2004cbb1f3_147
        value_154 = local_t2p_l1212_1a9f128058_150
        value_155 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_152, value_153, value_154, True, True)
        value_156 = local_t2p_l1212_1a9f128058_150
        value_157 = value_156
        value_158 = value_157
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_159)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1(state, local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1"
    if not _by_value:
        local_t2p_l1425_1dcc05f7da_0 = local_t2p_l1425_1dcc05f7da_0._value if not local_t2p_l1425_1dcc05f7da_0._state else local_t2p_l1425_1dcc05f7da_0.get()
        local_t2p_l1426_ff7fc8d328_1 = local_t2p_l1426_ff7fc8d328_1._value if not local_t2p_l1426_ff7fc8d328_1._state else local_t2p_l1426_ff7fc8d328_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_12596416a1 = True
    try:
        value_3 = local_t2p_l1426_ff7fc8d328_1
        value_4 = local_t2p_l1425_1dcc05f7da_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb(state, local_t2p_l1437_9a268fad33_0, local_t2p_l1438_abc0c0ef06_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb"
    if not _by_value:
        local_t2p_l1437_9a268fad33_0 = local_t2p_l1437_9a268fad33_0._value if not local_t2p_l1437_9a268fad33_0._state else local_t2p_l1437_9a268fad33_0.get()
        local_t2p_l1438_abc0c0ef06_1 = local_t2p_l1438_abc0c0ef06_1._value if not local_t2p_l1438_abc0c0ef06_1._state else local_t2p_l1438_abc0c0ef06_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb, unit_514c3ba0a3be, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb = True
    try:
        value_3 = local_t2p_l1438_abc0c0ef06_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l1438_abc0c0ef06_1
            value_6 = local_t2p_l1437_9a268fad33_0
            value_7 = _Cell(value_6)
            def value_8(capture0):
                def invoke(argument1):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557(state, capture0, _Cell(argument1))
                def clone():
                    value_9 = capture0._value if not capture0._state else capture0.get()
                    value_10 = _Cell(value_9)
                    return value_8(value_10)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d4d908557), (state, capture0,))
            value_11 = value_8(value_7)
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        else:
            value_13 = local_t2p_l1438_abc0c0ef06_1
            value_14 = local_t2p_l1437_9a268fad33_0
            value_15 = _Cell(value_14)
            def value_16(capture0):
                def invoke(argument1):
                    return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802(state, capture0, _Cell(argument1))
                def clone():
                    value_17 = capture0._value if not capture0._state else capture0.get()
                    value_18 = _Cell(value_17)
                    return value_16(value_18)
                return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_401e5c8802), (state, capture0,))
            value_19 = value_16(value_15)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682(state, local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682"
    if not _by_value:
        local_t2p_l1463_1d138152f1_1 = local_t2p_l1463_1d138152f1_1._value if not local_t2p_l1463_1d138152f1_1._state else local_t2p_l1463_1d138152f1_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682 = True
    try:
        value_3 = local_t2p_l1463_1d138152f1_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64"
    if not _by_value:
        local_t2p_l1491_dd7adf9f24_0 = local_t2p_l1491_dd7adf9f24_0._value if not local_t2p_l1491_dd7adf9f24_0._state else local_t2p_l1491_dd7adf9f24_0.get()
        local_t2p_l1492_348720cefc_1 = local_t2p_l1492_348720cefc_1._value if not local_t2p_l1492_348720cefc_1._state else local_t2p_l1492_348720cefc_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64, unit_4d89f1d7a209, unit_7d0fb497d195, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64 = True
    try:
        value_3 = local_t2p_l1492_348720cefc_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1493_3e03d262cd_4 = value_4
        value_6 = "committed"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1494_94e871ed7a_7 = value_7
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l1495_4f1b626b35_9 = value_9
        value_11 = local_t2p_l1493_3e03d262cd_4
        value_12 = local_t2p_l1494_94e871ed7a_7
        value_13 = local_t2p_l1495_4f1b626b35_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l1495_4f1b626b35_9
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l1492_348720cefc_1
        value_19 = local_t2p_l1491_dd7adf9f24_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a(state, local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a"
    if not _by_value:
        local_t2p_l1523_60ece38d42_0 = local_t2p_l1523_60ece38d42_0._value if not local_t2p_l1523_60ece38d42_0._state else local_t2p_l1523_60ece38d42_0.get()
        local_t2p_l1524_0d5aecad37_1 = local_t2p_l1524_0d5aecad37_1._value if not local_t2p_l1524_0d5aecad37_1._state else local_t2p_l1524_0d5aecad37_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a, unit_46d50e75275d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a = True
    try:
        value_3 = local_t2p_l1524_0d5aecad37_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "impl_27854", "impl", False, True)
        value_5 = local_t2p_l1524_0d5aecad37_1
        value_6 = local_t2p_l1523_60ece38d42_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_265_779d41eeb8), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678(state, local_t2p_l1525_6ce5f32d6a_0, local_t2p_l1526_ae5860fdbb_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678"
    if not _by_value:
        local_t2p_l1525_6ce5f32d6a_0 = local_t2p_l1525_6ce5f32d6a_0._value if not local_t2p_l1525_6ce5f32d6a_0._state else local_t2p_l1525_6ce5f32d6a_0.get()
        local_t2p_l1526_ae5860fdbb_1 = local_t2p_l1526_ae5860fdbb_1._value if not local_t2p_l1526_ae5860fdbb_1._state else local_t2p_l1526_ae5860fdbb_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678 = True
    try:
        value_3 = local_t2p_l1526_ae5860fdbb_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l1526_ae5860fdbb_1
            value_6 = local_t2p_l1525_6ce5f32d6a_0
            value_7 = _Cell(value_6)
            def value_8(capture0):
                def invoke(argument1):
                    return fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a(state, capture0, _Cell(argument1))
                def clone():
                    value_9 = capture0._value if not capture0._state else capture0.get()
                    value_10 = _Cell(value_9)
                    return value_8(value_10)
                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_4573993f8a), (state, capture0,))
            value_11 = value_8(value_7)
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        else:
            value_13 = local_t2p_l1526_ae5860fdbb_1
            value_14 = local_t2p_l1525_6ce5f32d6a_0
            value_15 = _Cell(value_14)
            def value_16(capture0):
                def invoke(argument1):
                    return fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64(state, capture0, _Cell(argument1))
                def clone():
                    value_17 = capture0._value if not capture0._state else capture0.get()
                    value_18 = _Cell(value_17)
                    return value_16(value_18)
                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_1c4cf20e64), (state, capture0,))
            value_19 = value_16(value_15)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc(state, local_t2p_l1563_0b31a137e5_0, local_t2p_l1564_e5776ec7dd_1, local_t2p_l1565_1c867710b4_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc"
    if not _by_value:
        local_t2p_l1563_0b31a137e5_0 = local_t2p_l1563_0b31a137e5_0._value if not local_t2p_l1563_0b31a137e5_0._state else local_t2p_l1563_0b31a137e5_0.get()
        local_t2p_l1564_e5776ec7dd_1 = local_t2p_l1564_e5776ec7dd_1._value if not local_t2p_l1564_e5776ec7dd_1._state else local_t2p_l1564_e5776ec7dd_1.get()
        local_t2p_l1565_1c867710b4_2 = local_t2p_l1565_1c867710b4_2._value if not local_t2p_l1565_1c867710b4_2._state else local_t2p_l1565_1c867710b4_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_b7925214bc = True
    try:
        value_4 = local_t2p_l1565_1c867710b4_2
        value_5 = local_t2p_l1565_1c867710b4_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l1563_0b31a137e5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1564_e5776ec7dd_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_11(value_14, value_16)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a(state, local_t2p_l1572_4daf635c62_0, local_t2p_l1573_d074ebd4a5_1, local_t2p_l1574_538c9becae_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a"
    if not _by_value:
        local_t2p_l1572_4daf635c62_0 = local_t2p_l1572_4daf635c62_0._value if not local_t2p_l1572_4daf635c62_0._state else local_t2p_l1572_4daf635c62_0.get()
        local_t2p_l1573_d074ebd4a5_1 = local_t2p_l1573_d074ebd4a5_1._value if not local_t2p_l1573_d074ebd4a5_1._state else local_t2p_l1573_d074ebd4a5_1.get()
        local_t2p_l1574_538c9becae_2 = local_t2p_l1574_538c9becae_2._value if not local_t2p_l1574_538c9becae_2._state else local_t2p_l1574_538c9becae_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a, unit_2f3b6f3333d2, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ce1b27041777, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_0b3c6fa55a = True
    try:
        value_4 = local_t2p_l1574_538c9becae_2
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_fiber_ts:4809", "runDisposable", 1.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l1572_4daf635c62_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l1575_20a0f2bf0e_12 = _Cell(value_12)
        value_14 = local_t2p_l1575_20a0f2bf0e_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_15, "runDisposable", True, True)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_16, True)
        value_18 = local_t2p_l1574_538c9becae_2
        value_19 = local_t2p_l1572_4daf635c62_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1573_d074ebd4a5_1
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1):
            def invoke(argument2):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                return value_23(value_25, value_27)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_275_fb96dd5eab), (state, capture0, capture1,))
        value_28 = value_23(value_20, value_22)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d(state, local_t2p_l1774_3bfeff7585_0, local_t2p_l1775_97ccce7152_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d"
    if not _by_value:
        local_t2p_l1774_3bfeff7585_0 = local_t2p_l1774_3bfeff7585_0._value if not local_t2p_l1774_3bfeff7585_0._state else local_t2p_l1774_3bfeff7585_0.get()
        local_t2p_l1775_97ccce7152_1 = local_t2p_l1775_97ccce7152_1._value if not local_t2p_l1775_97ccce7152_1._state else local_t2p_l1775_97ccce7152_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d, unit_4d00454b338b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d = True
    try:
        value_3 = local_t2p_l1775_97ccce7152_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "fiber_28889", True)
        local_t2p_l1776_f2ca7f733e_4 = value_4
        value_6 = local_t2p_l1776_f2ca7f733e_4
        value_7 = "_refresh"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1777_47f7a2cd25_9 = value_9
        value_11 = local_t2p_l1776_f2ca7f733e_4
        value_12 = local_t2p_l1777_47f7a2cd25_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1778_85a84d4ab1_13 = value_13
        value_15 = local_t2p_l1778_85a84d4ab1_13
        value_16 = local_t2p_l1776_f2ca7f733e_4
        value_17 = local_t2p_l1777_47f7a2cd25_9
        value_18 = _Vector([], 0)
        local_t2p_l1779_f7c40e9cf6_18 = _Cell(value_18)
        value_20 = local_t2p_l1779_f7c40e9cf6_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = local_t2p_l1775_97ccce7152_1
        value_25 = local_t2p_l1774_3bfeff7585_0
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3(state, capture0, _Cell(argument1))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                return value_27(value_29)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3), (state, capture0,))
        value_30 = value_27(value_26)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc(state, local_t2p_l2081_91e746e817_0, local_t2p_l2082_b133ec412f_1, local_t2p_l2083_eb28528119_2, local_t2p_l2084_d8c24e59da_3, local_t2p_l2085_1636a98ccb_4, local_t2p_l2086_1afdb1e639_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc"
    if not _by_value:
        local_t2p_l2081_91e746e817_0 = local_t2p_l2081_91e746e817_0._value if not local_t2p_l2081_91e746e817_0._state else local_t2p_l2081_91e746e817_0.get()
        local_t2p_l2082_b133ec412f_1 = local_t2p_l2082_b133ec412f_1._value if not local_t2p_l2082_b133ec412f_1._state else local_t2p_l2082_b133ec412f_1.get()
        local_t2p_l2083_eb28528119_2 = local_t2p_l2083_eb28528119_2._value if not local_t2p_l2083_eb28528119_2._state else local_t2p_l2083_eb28528119_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_10332__ff22caa3bc = True
    try:
        value_7 = local_t2p_l2083_eb28528119_2
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "fibers", True)
        local_t2p_l2087_7ab6240dc0_8 = value_8
        value_10 = local_t2p_l2087_7ab6240dc0_8
        value_11 = "add"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l2088_c9c74dd12a_13 = value_13
        value_15 = local_t2p_l2087_7ab6240dc0_8
        value_16 = local_t2p_l2088_c9c74dd12a_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l2089_45b0b1a2e8_17 = value_17
        value_19 = local_t2p_l2089_45b0b1a2e8_17
        value_20 = local_t2p_l2087_7ab6240dc0_8
        value_21 = local_t2p_l2088_c9c74dd12a_13
        value_22 = local_t2p_l2082_b133ec412f_1
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l2090_40d09093cb_24 = _Cell(value_24)
        value_26 = local_t2p_l2090_40d09093cb_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_27, True)
        value_29 = value_28
        value_30 = local_t2p_l2082_b133ec412f_1
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l2083_eb28528119_2
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l2081_91e746e817_0
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                return value_36(value_39, value_42, value_44)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54), (state, capture0, capture1, capture2,))
        value_45 = value_36(value_31, value_33, value_35)
        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 0.0, value_45, True)
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0(state, local_t2p_l2108_9e66f3446d_0, local_t2p_l2109_5d405c40ec_1, local_t2p_l2110_cc7109ba0f_2, local_t2p_l2111_6ade49251f_3, local_t2p_l2112_efb6af0976_4, local_t2p_l2113_72e716c4eb_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0"
    if not _by_value:
        local_t2p_l2108_9e66f3446d_0 = local_t2p_l2108_9e66f3446d_0._value if not local_t2p_l2108_9e66f3446d_0._state else local_t2p_l2108_9e66f3446d_0.get()
        local_t2p_l2109_5d405c40ec_1 = local_t2p_l2109_5d405c40ec_1._value if not local_t2p_l2109_5d405c40ec_1._state else local_t2p_l2109_5d405c40ec_1.get()
        local_t2p_l2110_cc7109ba0f_2 = local_t2p_l2110_cc7109ba0f_2._value if not local_t2p_l2110_cc7109ba0f_2._state else local_t2p_l2110_cc7109ba0f_2.get()
        local_t2p_l2111_6ade49251f_3 = local_t2p_l2111_6ade49251f_3._value if not local_t2p_l2111_6ade49251f_3._state else local_t2p_l2111_6ade49251f_3.get()
        local_t2p_l2113_72e716c4eb_5 = local_t2p_l2113_72e716c4eb_5._value if not local_t2p_l2113_72e716c4eb_5._state else local_t2p_l2113_72e716c4eb_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0, unit_51fda80c043a, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0 = True
    try:
        value_7 = local_t2p_l2108_9e66f3446d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2109_5d405c40ec_1
        value_10 = local_t2p_l2113_72e716c4eb_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2110_cc7109ba0f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2111_6ade49251f_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2113_72e716c4eb_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_fn_11576__2513c11e9a(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4(state, local_t2p_l2118_3a811a72ad_0, local_t2p_l2119_d25c22f72e_1, local_t2p_l2120_0c71126b93_2, local_t2p_l2121_c76f1d3870_3, local_t2p_l2122_6c96736bc2_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4"
    if not _by_value:
        local_t2p_l2118_3a811a72ad_0 = local_t2p_l2118_3a811a72ad_0._value if not local_t2p_l2118_3a811a72ad_0._state else local_t2p_l2118_3a811a72ad_0.get()
        local_t2p_l2119_d25c22f72e_1 = local_t2p_l2119_d25c22f72e_1._value if not local_t2p_l2119_d25c22f72e_1._state else local_t2p_l2119_d25c22f72e_1.get()
        local_t2p_l2120_0c71126b93_2 = local_t2p_l2120_0c71126b93_2._value if not local_t2p_l2120_0c71126b93_2._state else local_t2p_l2120_0c71126b93_2.get()
        local_t2p_l2122_6c96736bc2_4 = local_t2p_l2122_6c96736bc2_4._value if not local_t2p_l2122_6c96736bc2_4._state else local_t2p_l2122_6c96736bc2_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4, unit_514c3ba0a3be
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4 = True
    try:
        value_6 = local_t2p_l2118_3a811a72ad_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l2122_6c96736bc2_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2119_d25c22f72e_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2120_0c71126b93_2
        value_13 = _Cell(value_12)
        value_14 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_fn_12288__7cc01ae34c(state, value_7, value_9, value_11, value_13)
        return value_14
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "INACTIVE", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
