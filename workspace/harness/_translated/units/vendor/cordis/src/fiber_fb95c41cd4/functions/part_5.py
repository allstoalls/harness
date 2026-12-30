# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7 = False
def fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7"
    if not _by_value:
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
        local_t2p_l10_bfb1783f2d_4 = local_t2p_l10_bfb1783f2d_4._value if not local_t2p_l10_bfb1783f2d_4._state else local_t2p_l10_bfb1783f2d_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l11_3de17e38ad_6 = value_6
        value_8 = local_t2p_l9_48b1474cb7_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "Config", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l10_bfb1783f2d_4
            raise _Return(value_15)
        else:
            pass
        value_16 = local_t2p_l11_3de17e38ad_6
        value_17 = local_t2p_l9_48b1474cb7_3
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "Config", True)
        value_19 = "~standard"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_18, value_20, True)
        local_t2p_l12_ce5cecb714_21 = value_21
        value_23 = local_t2p_l12_ce5cecb714_21
        value_24 = "validate"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l13_7c5e0b83ce_26 = value_26
        value_28 = local_t2p_l12_ce5cecb714_21
        value_29 = local_t2p_l13_7c5e0b83ce_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l14_1e0578a88a_30 = value_30
        value_32 = local_t2p_l14_1e0578a88a_30
        value_33 = local_t2p_l12_ce5cecb714_21
        value_34 = local_t2p_l13_7c5e0b83ce_26
        value_35 = local_t2p_l10_bfb1783f2d_4
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l15_c11a0aeb31_37 = _Cell(value_37)
        value_39 = local_t2p_l15_c11a0aeb31_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
        value_42 = value_41
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_42, True)
        value_44 = local_t2p_l11_3de17e38ad_6
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = "then"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_45, value_47, True)
        value_49 = value_48
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
        if value_51:
            value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "TypeError", True, True)
            value_53 = "Async config validation is not supported"
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l16_0ee134e0ea_56 = _Cell(value_56)
            value_58 = local_t2p_l16_0ee134e0ea_56
            value_59 = value_58
            value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_52, value_59, True)
            raise _Thrown("_exception_e18b50ad06c684", value_60, True)
        else:
            pass
        value_61 = local_t2p_l11_3de17e38ad_6
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "issues", True)
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_65 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04
            value_65 = value_65._value if not value_65._state else value_65.get()
            value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, "ValidationError", True)
            value_67 = local_t2p_l11_3de17e38ad_6
            value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
            value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "issues", True)
            value_70 = _Cell(value_69)
            value_71 = _Vector([value_70], 1)
            local_t2p_l17_abcbcd630c_71 = _Cell(value_71)
            value_73 = local_t2p_l17_abcbcd630c_71
            value_74 = value_73
            value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_66, value_74, True)
            raise _Thrown("_exception_e18b50ad06c684", value_75, True)
        else:
            value_76 = local_t2p_l11_3de17e38ad_6
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "value", True)
            raise _Return(value_78)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_79)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, local_t2p_l721_7cc20d5e03_2, local_t2p_l722_eadf510c11_3, local_t2p_l723_b1605f31d7_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232"
    if not _by_value:
        local_t2p_l720_5eb1284116_1 = local_t2p_l720_5eb1284116_1._value if not local_t2p_l720_5eb1284116_1._state else local_t2p_l720_5eb1284116_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18933__746b357232 = True
    try:
        value_6 = local_t2p_l720_5eb1284116_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _Vector([], 0)
        local_t2p_l724_f6c3da6884_9 = _Cell(value_9)
        value_11 = local_t2p_l724_f6c3da6884_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_12, "dispose", True, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814(state, local_t2p_l740_230f100a43_0, local_t2p_l741_e8080ec6eb_1, local_t2p_l742_10aee942ea_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814"
    if not _by_value:
        local_t2p_l740_230f100a43_0 = local_t2p_l740_230f100a43_0._value if not local_t2p_l740_230f100a43_0._state else local_t2p_l740_230f100a43_0.get()
        local_t2p_l741_e8080ec6eb_1 = local_t2p_l741_e8080ec6eb_1._value if not local_t2p_l741_e8080ec6eb_1._state else local_t2p_l741_e8080ec6eb_1.get()
        local_t2p_l742_10aee942ea_2 = local_t2p_l742_10aee942ea_2._value if not local_t2p_l742_10aee942ea_2._state else local_t2p_l742_10aee942ea_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814 = True
    try:
        value_4 = local_t2p_l742_10aee942ea_2
        value_5 = local_t2p_l742_10aee942ea_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l740_230f100a43_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l741_e8080ec6eb_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7(state, local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1, local_t2p_l856_5b0935ece8_2, local_t2p_l857_d26d744a14_3, local_t2p_l858_b94bc366e1_4, local_t2p_l859_766004e18a_5, local_t2p_l860_be2c5d7a16_6, local_t2p_l861_4b34706d3a_7, local_t2p_l862_a313879781_8, local_t2p_l863_185c50f04b_9, local_t2p_l864_9b48ecaf9c_10, local_t2p_l865_9958778c42_11, local_t2p_l866_cb98f1d38d_12, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7"
    if not _by_value:
        local_t2p_l854_15d1a88b43_0 = local_t2p_l854_15d1a88b43_0._value if not local_t2p_l854_15d1a88b43_0._state else local_t2p_l854_15d1a88b43_0.get()
        local_t2p_l855_9448e4b991_1 = local_t2p_l855_9448e4b991_1._value if not local_t2p_l855_9448e4b991_1._state else local_t2p_l855_9448e4b991_1.get()
        local_t2p_l856_5b0935ece8_2 = local_t2p_l856_5b0935ece8_2._value if not local_t2p_l856_5b0935ece8_2._state else local_t2p_l856_5b0935ece8_2.get()
        local_t2p_l857_d26d744a14_3 = local_t2p_l857_d26d744a14_3._value if not local_t2p_l857_d26d744a14_3._state else local_t2p_l857_d26d744a14_3.get()
        local_t2p_l858_b94bc366e1_4 = local_t2p_l858_b94bc366e1_4._value if not local_t2p_l858_b94bc366e1_4._state else local_t2p_l858_b94bc366e1_4.get()
        local_t2p_l859_766004e18a_5 = local_t2p_l859_766004e18a_5._value if not local_t2p_l859_766004e18a_5._state else local_t2p_l859_766004e18a_5.get()
        local_t2p_l860_be2c5d7a16_6 = local_t2p_l860_be2c5d7a16_6._value if not local_t2p_l860_be2c5d7a16_6._state else local_t2p_l860_be2c5d7a16_6.get()
        local_t2p_l861_4b34706d3a_7 = local_t2p_l861_4b34706d3a_7._value if not local_t2p_l861_4b34706d3a_7._state else local_t2p_l861_4b34706d3a_7.get()
        local_t2p_l862_a313879781_8 = local_t2p_l862_a313879781_8._value if not local_t2p_l862_a313879781_8._state else local_t2p_l862_a313879781_8.get()
        local_t2p_l863_185c50f04b_9 = local_t2p_l863_185c50f04b_9._value if not local_t2p_l863_185c50f04b_9._state else local_t2p_l863_185c50f04b_9.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7, unit_4d89f1d7a209, unit_5bbac5f8a3a6, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7 = True
    try:
        value_14 = local_t2p_l856_5b0935ece8_2
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "epoch", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        value_18 = not (value_17)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = local_t2p_l859_766004e18a_5
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
            if value_24:
                value_26 = local_t2p_l860_be2c5d7a16_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
                value_25 = value_27
            else:
                value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                value_25 = value_28
            return value_25
        else:
            pass
        value_29 = local_t2p_l856_5b0935ece8_2
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        local_t2p_l867_d5f4830ac0_30 = value_30
        value_32 = "epoch"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        local_t2p_l868_2819ecb2dc_33 = value_33
        value_35 = False
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        local_t2p_l869_068c6b426f_36 = value_36
        value_38 = local_t2p_l867_d5f4830ac0_30
        value_39 = local_t2p_l868_2819ecb2dc_33
        value_40 = local_t2p_l869_068c6b426f_36
        value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_38, value_39, value_40, True, True)
        value_42 = local_t2p_l869_068c6b426f_36
        value_43 = value_42
        value_44 = value_43
        value_45 = local_t2p_l863_185c50f04b_9
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_48 = local_t2p_l854_15d1a88b43_0
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l855_9448e4b991_1
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l857_d26d744a14_3
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l858_b94bc366e1_4
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l861_4b34706d3a_7
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l862_a313879781_8
        value_59 = _Cell(value_58)
        def value_60(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _Cell(value_61)
                value_63 = capture1._value if not capture1._state else capture1.get()
                value_64 = _Cell(value_63)
                value_65 = capture2._value if not capture2._state else capture2.get()
                value_66 = _Cell(value_65)
                value_67 = capture3._value if not capture3._state else capture3.get()
                value_68 = _Cell(value_67)
                value_69 = capture4._value if not capture4._state else capture4.get()
                value_70 = _Cell(value_69)
                value_71 = capture5._value if not capture5._state else capture5.get()
                value_72 = _Cell(value_71)
                return value_60(value_62, value_64, value_66, value_68, value_70, value_72)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1998_81fc10c655), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_73 = value_60(value_49, value_51, value_53, value_55, value_57, value_59)
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_73, True)
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_75], 1)
        local_t2p_l870_1c97df3b8c_76 = _Cell(value_76)
        value_78 = local_t2p_l870_1c97df3b8c_76
        value_79 = value_78
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_46, value_47, value_79, "finalizeDisposal", True, True)
        return value_80
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_81
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481(state, local_t2p_l977_5ddcbbd744_0, local_t2p_l978_83591d0c96_1, local_t2p_l979_34bd622c05_2, local_t2p_l980_a8ab78fe8b_3, local_t2p_l981_fdcc19d9fb_4, local_t2p_l982_9f3ce3e41f_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481"
    if not _by_value:
        local_t2p_l977_5ddcbbd744_0 = local_t2p_l977_5ddcbbd744_0._value if not local_t2p_l977_5ddcbbd744_0._state else local_t2p_l977_5ddcbbd744_0.get()
        local_t2p_l978_83591d0c96_1 = local_t2p_l978_83591d0c96_1._value if not local_t2p_l978_83591d0c96_1._state else local_t2p_l978_83591d0c96_1.get()
        local_t2p_l979_34bd622c05_2 = local_t2p_l979_34bd622c05_2._value if not local_t2p_l979_34bd622c05_2._state else local_t2p_l979_34bd622c05_2.get()
        local_t2p_l980_a8ab78fe8b_3 = local_t2p_l980_a8ab78fe8b_3._value if not local_t2p_l980_a8ab78fe8b_3._state else local_t2p_l980_a8ab78fe8b_3.get()
        local_t2p_l982_9f3ce3e41f_5 = local_t2p_l982_9f3ce3e41f_5._value if not local_t2p_l982_9f3ce3e41f_5._state else local_t2p_l982_9f3ce3e41f_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481 = True
    try:
        value_7 = local_t2p_l977_5ddcbbd744_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l978_83591d0c96_1
        value_10 = local_t2p_l982_9f3ce3e41f_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l979_34bd622c05_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l980_a8ab78fe8b_3
        value_15 = _Cell(value_14)
        value_16 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797(state, local_t2p_l1113_b2a2107126_0, local_t2p_l1114_b0fac9944d_1, local_t2p_l1115_dbd1b89ee8_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797"
    if not _by_value:
        local_t2p_l1113_b2a2107126_0 = local_t2p_l1113_b2a2107126_0._value if not local_t2p_l1113_b2a2107126_0._state else local_t2p_l1113_b2a2107126_0.get()
        local_t2p_l1114_b0fac9944d_1 = local_t2p_l1114_b0fac9944d_1._value if not local_t2p_l1114_b0fac9944d_1._state else local_t2p_l1114_b0fac9944d_1.get()
        local_t2p_l1115_dbd1b89ee8_2 = local_t2p_l1115_dbd1b89ee8_2._value if not local_t2p_l1115_dbd1b89ee8_2._state else local_t2p_l1115_dbd1b89ee8_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797, unit_065c0f55de4e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1721_a429c9e797 = True
    try:
        value_4 = local_t2p_l1113_b2a2107126_0
        value_5 = local_t2p_l1114_b0fac9944d_1
        value_6 = local_t2p_l1115_dbd1b89ee8_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l1115_dbd1b89ee8_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac(state, local_t2p_l1188_6e0034f751_0, local_t2p_l1189_3bb59b895a_1, local_t2p_l1190_7168b3a1f4_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac"
    if not _by_value:
        local_t2p_l1188_6e0034f751_0 = local_t2p_l1188_6e0034f751_0._value if not local_t2p_l1188_6e0034f751_0._state else local_t2p_l1188_6e0034f751_0.get()
        local_t2p_l1189_3bb59b895a_1 = local_t2p_l1189_3bb59b895a_1._value if not local_t2p_l1189_3bb59b895a_1._state else local_t2p_l1189_3bb59b895a_1.get()
        local_t2p_l1190_7168b3a1f4_2 = local_t2p_l1190_7168b3a1f4_2._value if not local_t2p_l1190_7168b3a1f4_2._state else local_t2p_l1190_7168b3a1f4_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac, unit_2f3b6f3333d2, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2217_50492519ac = True
    try:
        value_4 = local_t2p_l1188_6e0034f751_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1189_3bb59b895a_1
        value_7 = local_t2p_l1190_7168b3a1f4_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_method_22_32d6306cb7(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0(state, local_t2p_l1285_349f76df3f_0, local_t2p_l1286_6858a65314_1, local_t2p_l1287_6c91ae2312_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0"
    if not _by_value:
        local_t2p_l1285_349f76df3f_0 = local_t2p_l1285_349f76df3f_0._value if not local_t2p_l1285_349f76df3f_0._state else local_t2p_l1285_349f76df3f_0.get()
        local_t2p_l1286_6858a65314_1 = local_t2p_l1286_6858a65314_1._value if not local_t2p_l1286_6858a65314_1._state else local_t2p_l1286_6858a65314_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2426_06fb8090b0 = True
    try:
        value_4 = local_t2p_l1285_349f76df3f_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1286_6858a65314_1
        value_7 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_method_24_05c5546442(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc(state, local_t2p_l1361_81e2d0bbaa_0, local_t2p_l1362_19ec6714a5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc"
    if not _by_value:
        local_t2p_l1361_81e2d0bbaa_0 = local_t2p_l1361_81e2d0bbaa_0._value if not local_t2p_l1361_81e2d0bbaa_0._state else local_t2p_l1361_81e2d0bbaa_0.get()
        local_t2p_l1362_19ec6714a5_1 = local_t2p_l1362_19ec6714a5_1._value if not local_t2p_l1362_19ec6714a5_1._state else local_t2p_l1362_19ec6714a5_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d97ff78dbc = True
    try:
        value_3 = local_t2p_l1362_19ec6714a5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "_runner", True)
        local_t2p_l1363_a1cdd80621_5 = value_5
        value_7 = "epoch"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l1364_02d590daf2_8 = value_8
        value_10 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "INACTIVE", True)
        local_t2p_l1365_b7974e2deb_11 = value_11
        value_13 = local_t2p_l1363_a1cdd80621_5
        value_14 = local_t2p_l1364_02d590daf2_8
        value_15 = local_t2p_l1365_b7974e2deb_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l1365_b7974e2deb_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l1362_19ec6714a5_1
        value_21 = local_t2p_l1361_81e2d0bbaa_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff(state, local_t2p_l1377_36a11e78b3_0, local_t2p_l1378_074fdf6454_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff"
    if not _by_value:
        local_t2p_l1377_36a11e78b3_0 = local_t2p_l1377_36a11e78b3_0._value if not local_t2p_l1377_36a11e78b3_0._state else local_t2p_l1377_36a11e78b3_0.get()
        local_t2p_l1378_074fdf6454_1 = local_t2p_l1378_074fdf6454_1._value if not local_t2p_l1378_074fdf6454_1._state else local_t2p_l1378_074fdf6454_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff = True
    try:
        value_3 = local_t2p_l1378_074fdf6454_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "ctx", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "logger", True)
        local_t2p_l1379_4a04cc4616_6 = value_6
        value_8 = local_t2p_l1379_4a04cc4616_6
        value_9 = "error"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1380_0cf11bbdad_11 = value_11
        value_13 = local_t2p_l1379_4a04cc4616_6
        value_14 = local_t2p_l1380_0cf11bbdad_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1381_01a430b33d_15 = value_15
        value_17 = local_t2p_l1381_01a430b33d_15
        value_18 = local_t2p_l1379_4a04cc4616_6
        value_19 = local_t2p_l1380_0cf11bbdad_11
        value_20 = local_t2p_l1378_074fdf6454_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "reason_25976", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l1382_39d7107cdb_23 = _Cell(value_23)
        value_25 = local_t2p_l1382_39d7107cdb_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l1378_074fdf6454_1
        value_30 = local_t2p_l1377_36a11e78b3_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd(state, local_t2p_l1399_366d1f1bdd_0, local_t2p_l1400_13202c67ed_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd"
    if not _by_value:
        local_t2p_l1399_366d1f1bdd_0 = local_t2p_l1399_366d1f1bdd_0._value if not local_t2p_l1399_366d1f1bdd_0._state else local_t2p_l1399_366d1f1bdd_0.get()
        local_t2p_l1400_13202c67ed_1 = local_t2p_l1400_13202c67ed_1._value if not local_t2p_l1400_13202c67ed_1._state else local_t2p_l1400_13202c67ed_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd, unit_514c3ba0a3be, unit_a28d0c353178, unit_a3f5c78ce292, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5d53ea06bd = True
    try:
        value_3 = local_t2p_l1400_13202c67ed_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l1400_13202c67ed_1
            value_7 = local_t2p_l1399_366d1f1bdd_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_255_f66445f912), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l1400_13202c67ed_1
            value_15 = local_t2p_l1399_366d1f1bdd_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9(state, local_t2p_l1413_db7f8324f5_0, local_t2p_l1414_bb53569d08_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9"
    if not _by_value:
        local_t2p_l1413_db7f8324f5_0 = local_t2p_l1413_db7f8324f5_0._value if not local_t2p_l1413_db7f8324f5_0._state else local_t2p_l1413_db7f8324f5_0.get()
        local_t2p_l1414_bb53569d08_1 = local_t2p_l1414_bb53569d08_1._value if not local_t2p_l1414_bb53569d08_1._state else local_t2p_l1414_bb53569d08_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9, unit_46d50e75275d, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_b97e9f71b9 = True
    try:
        value_3 = local_t2p_l1414_bb53569d08_1
        value_4 = local_t2p_l1413_db7f8324f5_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_3, value_9, True)
        value_11 = local_t2p_l1414_bb53569d08_1
        value_12 = local_t2p_l1413_db7f8324f5_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_4a3c0223e2), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42(state, local_t2p_l1439_1cd52adf1f_0, local_t2p_l1440_c582685831_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42"
    if not _by_value:
        local_t2p_l1439_1cd52adf1f_0 = local_t2p_l1439_1cd52adf1f_0._value if not local_t2p_l1439_1cd52adf1f_0._state else local_t2p_l1439_1cd52adf1f_0.get()
        local_t2p_l1440_c582685831_1 = local_t2p_l1440_c582685831_1._value if not local_t2p_l1440_c582685831_1._state else local_t2p_l1440_c582685831_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42 = True
    try:
        value_3 = local_t2p_l1440_c582685831_1
        value_4 = local_t2p_l1440_c582685831_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_5, "", True)
        value_7 = local_t2p_l1440_c582685831_1
        value_8 = local_t2p_l1439_1cd52adf1f_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_255_fb6d8e25bb), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8(state, local_t2p_l1496_8947c97303_0, local_t2p_l1497_9cb091352b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8"
    if not _by_value:
        local_t2p_l1496_8947c97303_0 = local_t2p_l1496_8947c97303_0._value if not local_t2p_l1496_8947c97303_0._state else local_t2p_l1496_8947c97303_0.get()
        local_t2p_l1497_9cb091352b_1 = local_t2p_l1497_9cb091352b_1._value if not local_t2p_l1497_9cb091352b_1._state else local_t2p_l1497_9cb091352b_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8, unit_51fda80c043a, unit_5bbac5f8a3a6, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_eeff1120e8 = True
    try:
        value_3 = local_t2p_l1497_9cb091352b_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "impl_27854", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "ctx", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        local_t2p_l1498_b2674d39a4_6 = value_6
        value_8 = local_t2p_l1498_b2674d39a4_6
        value_9 = "_release"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1499_42784488eb_11 = value_11
        value_13 = local_t2p_l1498_b2674d39a4_6
        value_14 = local_t2p_l1499_42784488eb_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1500_256fbf4309_15 = value_15
        value_17 = local_t2p_l1500_256fbf4309_15
        value_18 = value_17.tag
        value_19 = value_18 == 0
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l1500_256fbf4309_15
            value_22 = value_21.tag
            value_23 = value_22 == 1
            value_20 = value_23
        if value_20:
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = value_25
        else:
            value_26 = local_t2p_l1500_256fbf4309_15
            value_27 = local_t2p_l1498_b2674d39a4_6
            value_28 = local_t2p_l1499_42784488eb_11
            value_29 = _Vector([], 0)
            local_t2p_l1501_29f929da22_29 = _Cell(value_29)
            value_31 = local_t2p_l1501_29f929da22_29
            value_32 = value_31
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_32, True)
            value_24 = value_33
        value_34 = value_24
        value_35 = local_t2p_l1497_9cb091352b_1
        value_36 = local_t2p_l1496_8947c97303_0
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678(state, capture0, _Cell(argument1))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee(state, local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee"
    if not _by_value:
        local_t2p_l1527_b5c3df7bb0_0 = local_t2p_l1527_b5c3df7bb0_0._value if not local_t2p_l1527_b5c3df7bb0_0._state else local_t2p_l1527_b5c3df7bb0_0.get()
        local_t2p_l1528_573427bb05_1 = local_t2p_l1528_573427bb05_1._value if not local_t2p_l1528_573427bb05_1._state else local_t2p_l1528_573427bb05_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee = True
    try:
        value_3 = local_t2p_l1528_573427bb05_1
        value_4 = local_t2p_l1528_573427bb05_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_5, "", True)
        value_7 = local_t2p_l1528_573427bb05_1
        value_8 = local_t2p_l1527_b5c3df7bb0_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e(state, local_t2p_l1547_fc82b9e6d7_0, local_t2p_l1548_6a253081ef_1, local_t2p_l1549_3e30524fd5_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e"
    if not _by_value:
        local_t2p_l1547_fc82b9e6d7_0 = local_t2p_l1547_fc82b9e6d7_0._value if not local_t2p_l1547_fc82b9e6d7_0._state else local_t2p_l1547_fc82b9e6d7_0.get()
        local_t2p_l1548_6a253081ef_1 = local_t2p_l1548_6a253081ef_1._value if not local_t2p_l1548_6a253081ef_1._state else local_t2p_l1548_6a253081ef_1.get()
        local_t2p_l1549_3e30524fd5_2 = local_t2p_l1549_3e30524fd5_2._value if not local_t2p_l1549_3e30524fd5_2._state else local_t2p_l1549_3e30524fd5_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e, unit_51fda80c043a, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_ab12a5fb0e = True
    try:
        value_4 = local_t2p_l1549_3e30524fd5_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "ctx", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "logger", True)
        local_t2p_l1550_3ce6083f5f_7 = value_7
        value_9 = local_t2p_l1550_3ce6083f5f_7
        value_10 = "error"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1551_ca47dee3aa_12 = value_12
        value_14 = local_t2p_l1550_3ce6083f5f_7
        value_15 = local_t2p_l1551_ca47dee3aa_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1552_aea2c7e525_16 = value_16
        value_18 = local_t2p_l1552_aea2c7e525_16
        value_19 = local_t2p_l1550_3ce6083f5f_7
        value_20 = local_t2p_l1551_ca47dee3aa_12
        value_21 = local_t2p_l1549_3e30524fd5_2
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "reason_27713", True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l1553_65593a3de1_24 = _Cell(value_24)
        value_26 = local_t2p_l1553_65593a3de1_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_27, True)
        value_29 = value_28
        value_30 = local_t2p_l1549_3e30524fd5_2
        value_31 = local_t2p_l1547_fc82b9e6d7_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l1548_6a253081ef_1
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1):
            def invoke(argument2):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _Cell(value_39)
                return value_35(value_38, value_40)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5), (state, capture0, capture1,))
        value_41 = value_35(value_32, value_34)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338(state, local_t2p_l1633_6d1d37446e_0, local_t2p_l1634_7cf79ce4ca_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338"
    if not _by_value:
        local_t2p_l1633_6d1d37446e_0 = local_t2p_l1633_6d1d37446e_0._value if not local_t2p_l1633_6d1d37446e_0._state else local_t2p_l1633_6d1d37446e_0.get()
        local_t2p_l1634_7cf79ce4ca_1 = local_t2p_l1634_7cf79ce4ca_1._value if not local_t2p_l1634_7cf79ce4ca_1._state else local_t2p_l1634_7cf79ce4ca_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338, unit_11ed6c08da3e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ce1b27041777, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338 = True
    try:
        value_3 = local_t2p_l1634_7cf79ce4ca_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l1635_2082b84d04_4 = value_4
        value_6 = local_t2p_l1635_2082b84d04_4
        value_7 = "all"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1636_4c9d6a5726_9 = value_9
        value_11 = local_t2p_l1635_2082b84d04_4
        value_12 = local_t2p_l1636_4c9d6a5726_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1637_e0c92e45a2_13 = value_13
        value_15 = local_t2p_l1637_e0c92e45a2_13
        value_16 = local_t2p_l1635_2082b84d04_4
        value_17 = local_t2p_l1636_4c9d6a5726_9
        value_18 = local_t2p_l1634_7cf79ce4ca_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "_disposables", True)
        local_t2p_l1638_d4f7f28a68_20 = value_20
        value_22 = local_t2p_l1638_d4f7f28a68_20
        value_23 = "clear"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l1639_87f990c5d2_25 = value_25
        value_27 = local_t2p_l1638_d4f7f28a68_20
        value_28 = local_t2p_l1639_87f990c5d2_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l1640_8725a5edfe_29 = value_29
        value_31 = local_t2p_l1640_8725a5edfe_29
        value_32 = local_t2p_l1638_d4f7f28a68_20
        value_33 = local_t2p_l1639_87f990c5d2_25
        value_34 = _Vector([], 0)
        local_t2p_l1641_809b853bb8_34 = _Cell(value_34)
        value_36 = local_t2p_l1641_809b853bb8_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_37, True)
        value_39 = value_38
        local_t2p_l1642_fac0e2f49c_39 = value_39
        value_41 = local_t2p_l1642_fac0e2f49c_39
        value_42 = "map"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l1643_d4ad2a95d2_44 = value_44
        value_46 = local_t2p_l1642_fac0e2f49c_39
        value_47 = local_t2p_l1643_d4ad2a95d2_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l1644_911c238d9f_48 = value_48
        value_50 = local_t2p_l1644_911c238d9f_48
        value_51 = local_t2p_l1642_fac0e2f49c_39
        value_52 = local_t2p_l1643_d4ad2a95d2_44
        value_53 = local_t2p_l1634_7cf79ce4ca_1
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_53, True)
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l1633_6d1d37446e_0
        value_57 = _Cell(value_56)
        def value_58(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                value_61 = _Cell(value_60)
                value_62 = capture1._value if not capture1._state else capture1.get()
                value_63 = _Cell(value_62)
                return value_58(value_61, value_63)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_17aa01e534), (state, capture0, capture1,))
        value_64 = value_58(value_55, value_57)
        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 1.0, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_66], 1)
        local_t2p_l1645_351ce8d156_67 = _Cell(value_67)
        value_69 = local_t2p_l1645_351ce8d156_67
        value_70 = value_69
        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_70, True)
        value_72 = value_71
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_73], 1)
        local_t2p_l1646_078e8ba391_74 = _Cell(value_74)
        value_76 = local_t2p_l1646_078e8ba391_74
        value_77 = value_76
        value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_77, True)
        value_79 = value_78
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_79, True)
        value_81 = local_t2p_l1634_7cf79ce4ca_1
        value_82 = local_t2p_l1633_6d1d37446e_0
        value_83 = _Cell(value_82)
        def value_84(capture0):
            def invoke(argument1):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9(state, capture0, _Cell(argument1))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                return value_84(value_86)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9), (state, capture0,))
        value_87 = value_84(value_83)
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_81, value_87, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6(state, local_t2p_l1749_56fde570e9_0, local_t2p_l1750_e488db930d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6"
    if not _by_value:
        local_t2p_l1749_56fde570e9_0 = local_t2p_l1749_56fde570e9_0._value if not local_t2p_l1749_56fde570e9_0._state else local_t2p_l1749_56fde570e9_0.get()
        local_t2p_l1750_e488db930d_1 = local_t2p_l1750_e488db930d_1._value if not local_t2p_l1750_e488db930d_1._state else local_t2p_l1750_e488db930d_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6 = True
    try:
        value_3 = local_t2p_l1750_e488db930d_1
        value_4 = local_t2p_l1750_e488db930d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1749_56fde570e9_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_285_1ae8a2bb27), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3(state, local_t2p_l1768_42c9df9c34_0, local_t2p_l1769_49d1eccc2f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3"
    if not _by_value:
        local_t2p_l1768_42c9df9c34_0 = local_t2p_l1768_42c9df9c34_0._value if not local_t2p_l1768_42c9df9c34_0._state else local_t2p_l1768_42c9df9c34_0.get()
        local_t2p_l1769_49d1eccc2f_1 = local_t2p_l1769_49d1eccc2f_1._value if not local_t2p_l1769_49d1eccc2f_1._state else local_t2p_l1769_49d1eccc2f_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_1f40af85a3 = True
    try:
        value_3 = local_t2p_l1769_49d1eccc2f_1
        value_4 = local_t2p_l1769_49d1eccc2f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "fiber_28889", True)
        local_t2p_l1770_1bbe12fe52_5 = value_5
        value_7 = local_t2p_l1770_1bbe12fe52_5
        value_8 = "await"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l1771_dbf24c329b_10 = value_10
        value_12 = local_t2p_l1770_1bbe12fe52_5
        value_13 = local_t2p_l1771_dbf24c329b_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l1772_72bdba7adb_14 = value_14
        value_16 = local_t2p_l1772_72bdba7adb_14
        value_17 = local_t2p_l1770_1bbe12fe52_5
        value_18 = local_t2p_l1771_dbf24c329b_10
        value_19 = _Vector([], 0)
        local_t2p_l1773_d2f56b3abe_19 = _Cell(value_19)
        value_21 = local_t2p_l1773_d2f56b3abe_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_24, True)
        value_26 = local_t2p_l1769_49d1eccc2f_1
        value_27 = local_t2p_l1768_42c9df9c34_0
        value_28 = _Cell(value_27)
        def value_29(capture0):
            def invoke(argument1):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7(state, capture0, _Cell(argument1))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _Cell(value_30)
                return value_29(value_31)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7), (state, capture0,))
        value_32 = value_29(value_28)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b(state, local_t2p_l2021_6c11494aa6_0, local_t2p_l2022_abd7266ad3_1, local_t2p_l2023_216a383f8e_2, local_t2p_l2024_1b5c157ef9_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b"
    if not _by_value:
        local_t2p_l2021_6c11494aa6_0 = local_t2p_l2021_6c11494aa6_0._value if not local_t2p_l2021_6c11494aa6_0._state else local_t2p_l2021_6c11494aa6_0.get()
        local_t2p_l2022_abd7266ad3_1 = local_t2p_l2022_abd7266ad3_1._value if not local_t2p_l2022_abd7266ad3_1._state else local_t2p_l2022_abd7266ad3_1.get()
        local_t2p_l2023_216a383f8e_2 = local_t2p_l2023_216a383f8e_2._value if not local_t2p_l2023_216a383f8e_2._state else local_t2p_l2023_216a383f8e_2.get()
        local_t2p_l2024_1b5c157ef9_3 = local_t2p_l2024_1b5c157ef9_3._value if not local_t2p_l2024_1b5c157ef9_3._state else local_t2p_l2024_1b5c157ef9_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_e9cce46d7b = True
    try:
        value_5 = local_t2p_l2024_1b5c157ef9_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "ctx", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "registry", True)
        local_t2p_l2025_8c86e5e9eb_8 = value_8
        value_10 = local_t2p_l2025_8c86e5e9eb_8
        value_11 = "delete"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l2026_c3ce8ca4e1_13 = value_13
        value_15 = local_t2p_l2025_8c86e5e9eb_8
        value_16 = local_t2p_l2026_c3ce8ca4e1_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l2027_7b6740b37e_17 = value_17
        value_19 = local_t2p_l2027_7b6740b37e_17
        value_20 = local_t2p_l2025_8c86e5e9eb_8
        value_21 = local_t2p_l2026_c3ce8ca4e1_13
        value_22 = local_t2p_l2022_abd7266ad3_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "callback", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2028_c3e23506d4_25 = _Cell(value_25)
        value_27 = local_t2p_l2028_c3e23506d4_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l2024_1b5c157ef9_3
        value_32 = local_t2p_l2021_6c11494aa6_0
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l2022_abd7266ad3_1
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l2023_216a383f8e_2
        value_37 = _Cell(value_36)
        def value_38(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                value_41 = _Cell(value_40)
                value_42 = capture1._value if not capture1._state else capture1.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture2._value if not capture2._state else capture2.get()
                value_46 = _Cell(value_45)
                return value_38(value_41, value_44, value_46)
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_103_b378381b24), (state, capture0, capture1, capture2,))
        value_47 = value_38(value_33, value_35, value_37)
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_47, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6(state, local_t2p_l2037_9cbfb3c1ef_0, local_t2p_l2038_28969877e9_1, local_t2p_l2039_f8881fe749_2, local_t2p_l2040_d7a048bb7f_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6"
    if not _by_value:
        local_t2p_l2037_9cbfb3c1ef_0 = local_t2p_l2037_9cbfb3c1ef_0._value if not local_t2p_l2037_9cbfb3c1ef_0._state else local_t2p_l2037_9cbfb3c1ef_0.get()
        local_t2p_l2038_28969877e9_1 = local_t2p_l2038_28969877e9_1._value if not local_t2p_l2038_28969877e9_1._state else local_t2p_l2038_28969877e9_1.get()
        local_t2p_l2039_f8881fe749_2 = local_t2p_l2039_f8881fe749_2._value if not local_t2p_l2039_f8881fe749_2._state else local_t2p_l2039_f8881fe749_2.get()
        local_t2p_l2040_d7a048bb7f_3 = local_t2p_l2040_d7a048bb7f_3._value if not local_t2p_l2040_d7a048bb7f_3._state else local_t2p_l2040_d7a048bb7f_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6, unit_2f3b6f3333d2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_0017e804e6 = True
    try:
        value_5 = local_t2p_l2040_d7a048bb7f_3
        value_6 = local_t2p_l2038_28969877e9_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "fibers", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "size", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l2041_07167ea18e_12 = value_12
        value_14 = local_t2p_l2041_07167ea18e_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l2040_d7a048bb7f_3
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17, True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "ctx", True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "registry", True)
            local_t2p_l2042_9a17d679af_20 = value_20
            value_22 = local_t2p_l2042_9a17d679af_20
            value_23 = "get"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l2043_6d6c4dfcc7_25 = value_25
            value_27 = local_t2p_l2042_9a17d679af_20
            value_28 = local_t2p_l2043_6d6c4dfcc7_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l2044_452e0118f2_29 = value_29
            value_31 = local_t2p_l2044_452e0118f2_29
            value_32 = local_t2p_l2042_9a17d679af_20
            value_33 = local_t2p_l2043_6d6c4dfcc7_25
            value_34 = local_t2p_l2038_28969877e9_1
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "callback", True)
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l2045_ad1b40c91f_37 = _Cell(value_37)
            value_39 = local_t2p_l2045_ad1b40c91f_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_40, True)
            value_42 = value_41
            value_43 = local_t2p_l2038_28969877e9_1
            value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_42, value_43, True)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_16 = value_46
        else:
            value_47 = local_t2p_l2041_07167ea18e_12
            value_16 = value_47
        value_48 = value_16
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_48, True)
        value_50 = local_t2p_l2040_d7a048bb7f_3
        value_51 = local_t2p_l2037_9cbfb3c1ef_0
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l2038_28969877e9_1
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l2039_f8881fe749_2
        value_56 = _Cell(value_55)
        def value_57(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                value_60 = _Cell(value_59)
                value_61 = capture1._value if not capture1._state else capture1.get()
                value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                value_63 = _Cell(value_62)
                value_64 = capture2._value if not capture2._state else capture2.get()
                value_65 = _Cell(value_64)
                return value_57(value_60, value_63, value_65)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_dc61373139), (state, capture0, capture1, capture2,))
        value_66 = value_57(value_52, value_54, value_56)
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_66, True)
        return None
    except _Return as returned:
        return returned.value
