# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3"
    if not _by_value:
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l22_ac72df1520_6 = local_t2p_l22_ac72df1520_6._value if not local_t2p_l22_ac72df1520_6._state else local_t2p_l22_ac72df1520_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_8312__f0b1b1e3a3 = True
    try:
        value_8 = local_t2p_l22_ac72df1520_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "global", True)
        local_t2p_l23_70c7383ef8_9 = _Cell(value_9)
        while True:
            value_11 = True
            if not value_11:
                break
            try:
                value_12 = local_t2p_l23_70c7383ef8_9._value if not local_t2p_l23_70c7383ef8_9._state else local_t2p_l23_70c7383ef8_9.get()
                value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
                value_14 = not (value_13)
                if value_14:
                    value_15 = local_t2p_l18_8601e4b9fd_2
                    value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
                    value_18 = not (value_17)
                    value_19 = value_18
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                    local_t2p_l23_70c7383ef8_9._value = value_20
                    local_t2p_l23_70c7383ef8_9._state = 0
                else:
                    raise _Break()
                value_21 = local_t2p_l23_70c7383ef8_9._value if not local_t2p_l23_70c7383ef8_9._state else local_t2p_l23_70c7383ef8_9.get()
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
                value_23 = not (value_22)
                if value_23:
                    value_24 = local_t2p_l18_8601e4b9fd_2
                    value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
                    local_t2p_l24_80c640f929_25 = value_25
                    value_27 = local_t2p_l24_80c640f929_25
                    value_28 = "call"
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                    value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
                    local_t2p_l25_e68f9c066f_30 = value_30
                    value_32 = local_t2p_l24_80c640f929_25
                    value_33 = local_t2p_l25_e68f9c066f_30
                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
                    local_t2p_l26_3953cfda15_34 = value_34
                    value_36 = local_t2p_l26_3953cfda15_34
                    value_37 = local_t2p_l24_80c640f929_25
                    value_38 = local_t2p_l25_e68f9c066f_30
                    value_39 = local_t2p_l17_abcbcd630c_1
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
                    value_41 = _Cell(value_40)
                    value_42 = local_t2p_l22_ac72df1520_6
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "ctx", True)
                    value_44 = _Cell(value_43)
                    value_45 = _Vector([value_41, value_44], 2)
                    local_t2p_l27_bbe1d21ecf_45 = _Cell(value_45)
                    value_47 = local_t2p_l27_bbe1d21ecf_45
                    value_48 = value_47
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_48, True)
                    value_50 = value_49
                    local_t2p_l23_70c7383ef8_9._value = value_50
                    local_t2p_l23_70c7383ef8_9._state = 0
                else:
                    raise _Break()
                raise _Break()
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
        value_51 = local_t2p_l23_70c7383ef8_9._value if not local_t2p_l23_70c7383ef8_9._state else local_t2p_l23_70c7383ef8_9.get()
        value_52 = value_51
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917 = False
def fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
        local_t2p_l73_0c46b7f83c_2 = local_t2p_l73_0c46b7f83c_2._value if not local_t2p_l73_0c46b7f83c_2._state else local_t2p_l73_0c46b7f83c_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917, unit_0dd3dce74113, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_783_71489d1917 = True
    try:
        value_4 = local_t2p_l71_410ee583b3_0
        value_5 = local_t2p_l72_8a8b358134_1
        value_6 = local_t2p_l73_0c46b7f83c_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l73_0c46b7f83c_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_method_7_f72f028f72(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5, local_t2p_l80_57d75c6e32_6, local_t2p_l81_ac80d6242e_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l76_7abea40ec6_2 = local_t2p_l76_7abea40ec6_2._value if not local_t2p_l76_7abea40ec6_2._state else local_t2p_l76_7abea40ec6_2.get()
        local_t2p_l77_93acd82ba8_3 = local_t2p_l77_93acd82ba8_3._value if not local_t2p_l77_93acd82ba8_3._state else local_t2p_l77_93acd82ba8_3.get()
        local_t2p_l81_ac80d6242e_7 = local_t2p_l81_ac80d6242e_7._value if not local_t2p_l81_ac80d6242e_7._state else local_t2p_l81_ac80d6242e_7.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_9052__c4d5076e26 = True
    try:
        value_9 = local_t2p_l77_93acd82ba8_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "removed", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l75_8904cfc5f1_1
            value_13 = "waterfall"
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
            value_16 = value_15
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
            if value_18:
                value_19 = local_t2p_l81_ac80d6242e_7
                local_t2p_l82_620cd159b2_19 = value_19
                value_21 = local_t2p_l82_620cd159b2_19
                value_22 = "at"
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
                local_t2p_l83_8862fa430a_24 = value_24
                value_26 = local_t2p_l82_620cd159b2_19
                value_27 = local_t2p_l83_8862fa430a_24
                value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
                local_t2p_l84_b80febd6a6_28 = value_28
                value_30 = local_t2p_l84_b80febd6a6_28
                value_31 = local_t2p_l82_620cd159b2_19
                value_32 = local_t2p_l83_8862fa430a_24
                value_33 = 1.0
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_34, True)
                value_36 = _Cell(value_35)
                value_37 = _Vector([value_36], 1)
                local_t2p_l85_d19e62c43f_37 = _Cell(value_37)
                value_39 = local_t2p_l85_d19e62c43f_37
                value_40 = value_39
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_40, True)
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_44 = _Vector([], 0)
                local_t2p_l86_e42fdd540d_44 = _Cell(value_44)
                value_46 = local_t2p_l86_e42fdd540d_44
                value_47 = value_46
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_47, "", False, True)
                return value_48
            else:
                pass
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_49
        else:
            pass
        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l87_b8501ed3b0_50 = value_50
        value_52 = local_t2p_l87_b8501ed3b0_50
        value_53 = "apply"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l88_53a4f681e3_55 = value_55
        value_57 = local_t2p_l87_b8501ed3b0_50
        value_58 = local_t2p_l88_53a4f681e3_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l89_8ab40717a2_59 = value_59
        value_61 = local_t2p_l89_8ab40717a2_59
        value_62 = local_t2p_l87_b8501ed3b0_50
        value_63 = local_t2p_l88_53a4f681e3_55
        value_64 = local_t2p_l77_93acd82ba8_3
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "callback", True)
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l76_7abea40ec6_2
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l81_ac80d6242e_7
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_66, value_69, value_71], 3)
        local_t2p_l90_7eadb0def4_72 = _Cell(value_72)
        value_74 = local_t2p_l90_7eadb0def4_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_75, True)
        value_77 = value_76
        return value_77
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7 = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7"
    if not _by_value:
        local_t2p_l191_cb775d94fb_3 = local_t2p_l191_cb775d94fb_3._value if not local_t2p_l191_cb775d94fb_3._state else local_t2p_l191_cb775d94fb_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_19017019f7 = True
    try:
        value_5 = local_t2p_l191_cb775d94fb_3
        value_6 = local_t2p_l191_cb775d94fb_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f"
    if not _by_value:
        local_t2p_l356_bd67c8ae33_0 = local_t2p_l356_bd67c8ae33_0._value if not local_t2p_l356_bd67c8ae33_0._state else local_t2p_l356_bd67c8ae33_0.get()
        local_t2p_l357_942e417ea2_1 = local_t2p_l357_942e417ea2_1._value if not local_t2p_l357_942e417ea2_1._state else local_t2p_l357_942e417ea2_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f, unit_3ab0ee1a2b48, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_543e04406f = True
    try:
        value_3 = local_t2p_l357_942e417ea2_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l358_0a0b7adb78_4 = value_4
        value_6 = local_t2p_l358_0a0b7adb78_4
        value_7 = "apply"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l359_4d42653e51_9 = value_9
        value_11 = local_t2p_l358_0a0b7adb78_4
        value_12 = local_t2p_l359_4d42653e51_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l360_0fb3d2e78f_13 = value_13
        value_15 = local_t2p_l360_0fb3d2e78f_13
        value_16 = local_t2p_l358_0a0b7adb78_4
        value_17 = local_t2p_l359_4d42653e51_9
        value_18 = local_t2p_l357_942e417ea2_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "hook_11121", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "callback", True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l357_942e417ea2_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "thisArg_11058", True)
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l357_942e417ea2_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "args_11032", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_21, value_24, value_27], 3)
        local_t2p_l361_5f6d7b4964_28 = _Cell(value_28)
        value_30 = local_t2p_l361_5f6d7b4964_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_31, True)
        value_33 = value_32
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_33, True)
        value_35 = local_t2p_l357_942e417ea2_1
        value_36 = local_t2p_l356_bd67c8ae33_0
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1):
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea(state, capture0, _Cell(argument1))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6(state, local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6"
    if not _by_value:
        local_t2p_l386_24bcf44e94_0 = local_t2p_l386_24bcf44e94_0._value if not local_t2p_l386_24bcf44e94_0._state else local_t2p_l386_24bcf44e94_0.get()
        local_t2p_l387_4172b1a838_1 = local_t2p_l387_4172b1a838_1._value if not local_t2p_l387_4172b1a838_1._state else local_t2p_l387_4172b1a838_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6, unit_a28d0c353178, unit_d52fb743b474
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_ee94e21be6 = True
    try:
        value_3 = local_t2p_l387_4172b1a838_1
        value_4 = local_t2p_l387_4172b1a838_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "thisArg_11058", value_5, True)
        value_7 = local_t2p_l387_4172b1a838_1
        value_8 = local_t2p_l386_24bcf44e94_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_91608a687c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458 = False
def fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458(state, local_t2p_l809_89e6ac0d34_0, local_t2p_l810_81e3dd0f30_1, local_t2p_l811_dbc73851c1_2, local_t2p_l812_8be75d12a9_3, local_t2p_l813_c80be2be52_4, local_t2p_l814_96e50a172b_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458"
    if not _by_value:
        local_t2p_l813_c80be2be52_4 = local_t2p_l813_c80be2be52_4._value if not local_t2p_l813_c80be2be52_4._state else local_t2p_l813_c80be2be52_4.get()
        local_t2p_l814_96e50a172b_5 = local_t2p_l814_96e50a172b_5._value if not local_t2p_l814_96e50a172b_5._state else local_t2p_l814_96e50a172b_5.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_fn_7692__fc928fe458 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "config", False, True)
        local_t2p_l815_2b5c5f8886_7 = value_7
        value_9 = local_t2p_l815_2b5c5f8886_7
        value_10 = local_t2p_l814_96e50a172b_5
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _Vector([], 0)
        local_t2p_l816_7a38bb7514_12 = _Cell(value_12)
        value_14 = local_t2p_l816_7a38bb7514_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_15, "next", True, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_16, True)
        value_18 = local_t2p_l813_c80be2be52_4
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "runtime", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_22 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_22, "resolveConfig", "resolveConfig", True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = local_t2p_l813_c80be2be52_4
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "runtime", True)
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l815_2b5c5f8886_7
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_27, value_30], 2)
            local_t2p_l817_3c945fe32a_31 = _Cell(value_31)
            value_33 = local_t2p_l817_3c945fe32a_31
            value_34 = value_33
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_34, "resolveConfig", True, True)
            value_21 = value_35
        else:
            value_36 = local_t2p_l815_2b5c5f8886_7
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            value_21 = value_37
        return value_21
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8 = False
def fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8(state, local_t2p_l823_f61a35aebc_0, local_t2p_l824_24222d541b_1, local_t2p_l825_ee2860b1a6_2, local_t2p_l826_eb84f48600_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8"
    if not _by_value:
        local_t2p_l823_f61a35aebc_0 = local_t2p_l823_f61a35aebc_0._value if not local_t2p_l823_f61a35aebc_0._state else local_t2p_l823_f61a35aebc_0.get()
        local_t2p_l824_24222d541b_1 = local_t2p_l824_24222d541b_1._value if not local_t2p_l824_24222d541b_1._state else local_t2p_l824_24222d541b_1.get()
        local_t2p_l825_ee2860b1a6_2 = local_t2p_l825_ee2860b1a6_2._value if not local_t2p_l825_ee2860b1a6_2._state else local_t2p_l825_ee2860b1a6_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8, unit_232313f05355, unit_3ab0ee1a2b48, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_930ccb153bdb, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d52fb743b474, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_b as unit_3ab0ee1a2b48
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8 = True
    try:
        value_5 = local_t2p_l824_24222d541b_1
        value_6 = local_t2p_l825_ee2860b1a6_2
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_5, "ctx", value_6, True)
        value_8 = local_t2p_l824_24222d541b_1
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l827_cb9fe9de61_9 = value_9
        value_11 = local_t2p_l827_cb9fe9de61_9
        value_12 = "create"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l828_23cbb029ff_14 = value_14
        value_16 = local_t2p_l827_cb9fe9de61_9
        value_17 = local_t2p_l828_23cbb029ff_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l829_99e41982d7_18 = value_18
        value_20 = local_t2p_l829_99e41982d7_18
        value_21 = local_t2p_l827_cb9fe9de61_9
        value_22 = local_t2p_l828_23cbb029ff_14
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l830_503ec3ddf1_25 = _Cell(value_25)
        value_27 = local_t2p_l830_503ec3ddf1_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_8, "_hooks", value_30, True)
        value_32 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, "defineProperty", "defineProperty", True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l824_24222d541b_1
        value_36 = _Cell(value_35)
        value_37 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_37, "symbols", "symbols", True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "tracker", True)
        value_40 = _Cell(value_39)
        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l831_ccd751c3fb_41 = value_41
        value_43 = local_t2p_l831_ccd751c3fb_41
        value_44 = "ctx"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "property", value_45, True)
        value_47 = local_t2p_l831_ccd751c3fb_41
        value_48 = True
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
        value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "noShadow", value_49, True)
        value_51 = local_t2p_l831_ccd751c3fb_41
        value_52 = value_51
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_36, value_40, value_53], 3)
        local_t2p_l832_11000a4a39_54 = _Cell(value_54)
        value_56 = local_t2p_l832_11000a4a39_54
        value_57 = value_56
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_57, "defineProperty", True, True)
        value_59 = local_t2p_l824_24222d541b_1
        local_t2p_l833_1647a4a6e9_59 = value_59
        value_61 = local_t2p_l833_1647a4a6e9_59
        value_62 = "on"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
        local_t2p_l834_20f6b72b5c_64 = value_64
        value_66 = local_t2p_l833_1647a4a6e9_59
        value_67 = local_t2p_l834_20f6b72b5c_64
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
        local_t2p_l835_11a38ffe53_68 = value_68
        value_70 = local_t2p_l835_11a38ffe53_68
        value_71 = local_t2p_l833_1647a4a6e9_59
        value_72 = local_t2p_l834_20f6b72b5c_64
        value_73 = "internal/listener"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l823_f61a35aebc_0
        value_77 = _Cell(value_76)
        def value_78(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_79 = capture0._value if not capture0._state else capture0.get()
                value_80 = _Cell(value_79)
                return value_78(value_80)
            return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_call_669_6d29e8f0dd), (state, capture0,))
        value_81 = value_78(value_77)
        value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", True, True, value_81, True)
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_75, value_83], 2)
        local_t2p_l836_70b0063153_84 = _Cell(value_84)
        value_86 = local_t2p_l836_70b0063153_84
        value_87 = value_86
        value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_87, True)
        value_89 = value_88
        value_90 = local_t2p_l824_24222d541b_1
        local_t2p_l837_b176fe1916_90 = value_90
        value_92 = local_t2p_l837_b176fe1916_90
        value_93 = "on"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_92, value_94, True)
        local_t2p_l838_d87e7a1018_95 = value_95
        value_97 = local_t2p_l837_b176fe1916_90
        value_98 = local_t2p_l838_d87e7a1018_95
        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_97, value_98, True)
        local_t2p_l839_a396722b54_99 = value_99
        value_101 = local_t2p_l839_a396722b54_99
        value_102 = local_t2p_l837_b176fe1916_90
        value_103 = local_t2p_l838_d87e7a1018_95
        value_104 = "internal/update"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = _Cell(value_105)
        value_107 = local_t2p_l823_f61a35aebc_0
        value_108 = _Cell(value_107)
        def value_109(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_110 = capture0._value if not capture0._state else capture0.get()
                value_111 = _Cell(value_110)
                return value_109(value_111)
            return _Function(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075, invoke, clone, state._function_code(unit_3ab0ee1a2b48.fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075), (state, capture0,))
        value_112 = value_109(value_108)
        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", True, True, value_112, True)
        value_114 = _Cell(value_113)
        value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l840_306f836722_115 = value_115
        value_117 = local_t2p_l840_306f836722_115
        value_118 = True
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "global", value_119, True)
        value_121 = local_t2p_l840_306f836722_115
        value_122 = True
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_122,))
        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "prepend", value_123, True)
        value_125 = local_t2p_l840_306f836722_115
        value_126 = value_125
        value_127 = _Cell(value_126)
        value_128 = _Vector([value_106, value_114, value_127], 3)
        local_t2p_l841_64d3f155f0_128 = _Cell(value_128)
        value_130 = local_t2p_l841_64d3f155f0_128
        value_131 = value_130
        value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_101, value_102, value_103, value_131, True)
        value_133 = value_132
        value_134 = local_t2p_l824_24222d541b_1
        local_t2p_l842_6642327029_134 = value_134
        value_136 = local_t2p_l842_6642327029_134
        value_137 = "on"
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
        local_t2p_l843_fa5e63dcb0_139 = value_139
        value_141 = local_t2p_l842_6642327029_134
        value_142 = local_t2p_l843_fa5e63dcb0_139
        value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
        local_t2p_l844_629c53ca5e_143 = value_143
        value_145 = local_t2p_l844_629c53ca5e_143
        value_146 = local_t2p_l842_6642327029_134
        value_147 = local_t2p_l843_fa5e63dcb0_139
        value_148 = "internal/config"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = _Cell(value_149)
        value_151 = local_t2p_l823_f61a35aebc_0
        value_152 = _Cell(value_151)
        def value_153(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_154 = capture0._value if not capture0._state else capture0.get()
                value_155 = _Cell(value_154)
                return value_153(value_155)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_call_769_6349a1aac3), (state, capture0,))
        value_156 = value_153(value_152)
        value_157 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_156, True)
        value_158 = _Cell(value_157)
        value_159 = _Vector([value_150, value_158], 2)
        local_t2p_l845_203952d32f_159 = _Cell(value_159)
        value_161 = local_t2p_l845_203952d32f_159
        value_162 = value_161
        value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_162, True)
        value_164 = value_163
        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_165
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256 = False
def fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256, unit_2e5ff991553d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        _linked_fn_vendor_cordis_src_events_ts_t2p_export_v_f1e0a18256 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_events_ts_EventsServic_a9c8fc015a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
