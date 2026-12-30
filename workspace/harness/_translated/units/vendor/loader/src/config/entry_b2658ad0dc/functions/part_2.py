# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893 = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893"
    if not _by_value:
        local_t2p_l72_8a8b358134_3 = local_t2p_l72_8a8b358134_3._value if not local_t2p_l72_8a8b358134_3._state else local_t2p_l72_8a8b358134_3.get()
        local_t2p_l73_0c46b7f83c_4 = local_t2p_l73_0c46b7f83c_4._value if not local_t2p_l73_0c46b7f83c_4._state else local_t2p_l73_0c46b7f83c_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893 = True
    try:
        value_6 = local_t2p_l72_8a8b358134_3
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_6, True)
        local_t2p_l74_dfd2936577_7 = value_7
        local_t2p_l75_8904cfc5f1_8 = _Cell(None, False)
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l74_dfd2936577_7
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_12, 0.0, True)
                local_t2p_l75_8904cfc5f1_8._value = value_13
                local_t2p_l75_8904cfc5f1_8._state = 0
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l76_7abea40ec6_13 = _Cell(value_11.value)
                    value_15 = None
                    try:
                        try:
                            def value_17():
                                nonlocal local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4
                                value_18 = None
                                try:
                                    try:
                                        value_20 = local_t2p_l74_dfd2936577_7
                                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_20, True)
                                    except _Thrown as value_19:
                                        if value_19.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l77_93acd82ba8_21 = _Cell(value_19.value)
                                        else:
                                            raise
                                except BaseException as value_19:
                                    value_18 = value_19
                                if not isinstance(value_18, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_18):
                                            pass
                                    except BaseException as value_19:
                                        value_18 = value_19
                                if value_18 is not None:
                                    raise value_18
                            value_17()
                        except _Thrown as value_16:
                            if value_16.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l78_74f2c69a00_22 = _Cell(value_16.value)
                            else:
                                raise
                    except BaseException as value_16:
                        value_15 = value_16
                    if not isinstance(value_15, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_15):
                                pass
                        except BaseException as value_16:
                            value_15 = value_16
                    if value_15 is not None:
                        raise value_15
                    value_24 = local_t2p_l76_7abea40ec6_13._value if not local_t2p_l76_7abea40ec6_13._state else local_t2p_l76_7abea40ec6_13.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_24, True)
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
        value_25 = local_t2p_l75_8904cfc5f1_8._value if not local_t2p_l75_8904cfc5f1_8._state else local_t2p_l75_8904cfc5f1_8.get()
        value_26 = value_25
        local_t2p_l79_e582939d8a_26 = value_26
        value_28 = local_t2p_l74_dfd2936577_7
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_28, 1.0, True)
        value_30 = local_t2p_l73_0c46b7f83c_4
        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_30, True)
        local_t2p_l80_57d75c6e32_31 = value_31
        local_t2p_l81_ac80d6242e_32 = _Cell(None, False)
        value_34 = None
        try:
            try:
                value_36 = local_t2p_l80_57d75c6e32_31
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_36, 0.0, True)
                local_t2p_l81_ac80d6242e_32._value = value_37
                local_t2p_l81_ac80d6242e_32._state = 0
            except _Thrown as value_35:
                if value_35.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l82_620cd159b2_37 = _Cell(value_35.value)
                    value_39 = None
                    try:
                        try:
                            def value_41():
                                nonlocal local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4
                                value_42 = None
                                try:
                                    try:
                                        value_44 = local_t2p_l80_57d75c6e32_31
                                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_44, True)
                                    except _Thrown as value_43:
                                        if value_43.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l83_8862fa430a_45 = _Cell(value_43.value)
                                        else:
                                            raise
                                except BaseException as value_43:
                                    value_42 = value_43
                                if not isinstance(value_42, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_42):
                                            pass
                                    except BaseException as value_43:
                                        value_42 = value_43
                                if value_42 is not None:
                                    raise value_42
                            value_41()
                        except _Thrown as value_40:
                            if value_40.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l84_b80febd6a6_46 = _Cell(value_40.value)
                            else:
                                raise
                    except BaseException as value_40:
                        value_39 = value_40
                    if not isinstance(value_39, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_39):
                                pass
                        except BaseException as value_40:
                            value_39 = value_40
                    if value_39 is not None:
                        raise value_39
                    value_48 = local_t2p_l82_620cd159b2_37._value if not local_t2p_l82_620cd159b2_37._state else local_t2p_l82_620cd159b2_37.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_48, True)
                else:
                    raise
        except BaseException as value_35:
            value_34 = value_35
        if not isinstance(value_34, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_34):
                    pass
            except BaseException as value_35:
                value_34 = value_35
        if value_34 is not None:
            raise value_34
        value_49 = local_t2p_l81_ac80d6242e_32._value if not local_t2p_l81_ac80d6242e_32._state else local_t2p_l81_ac80d6242e_32.get()
        value_50 = value_49
        local_t2p_l85_d19e62c43f_50 = value_50
        value_52 = local_t2p_l80_57d75c6e32_31
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_52, 1.0, True)
        value_54 = local_t2p_l79_e582939d8a_26
        local_t2p_l86_e42fdd540d_54 = value_54
        value_56 = local_t2p_l86_e42fdd540d_54
        value_57 = "localeCompare"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l87_b8501ed3b0_59 = value_59
        value_61 = local_t2p_l86_e42fdd540d_54
        value_62 = local_t2p_l87_b8501ed3b0_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l88_53a4f681e3_63 = value_63
        value_65 = local_t2p_l88_53a4f681e3_63
        value_66 = local_t2p_l86_e42fdd540d_54
        value_67 = local_t2p_l87_b8501ed3b0_59
        value_68 = local_t2p_l85_d19e62c43f_50
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_69], 1)
        local_t2p_l89_8ab40717a2_70 = _Cell(value_70)
        value_72 = local_t2p_l89_8ab40717a2_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_73, True)
        value_75 = value_74
        raise _Return(value_75)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403(state, local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403"
    if not _by_value:
        local_t2p_l169_cfb1510321_1 = local_t2p_l169_cfb1510321_1._value if not local_t2p_l169_cfb1510321_1._state else local_t2p_l169_cfb1510321_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_59a8d2c403 = True
    try:
        value_3 = local_t2p_l169_cfb1510321_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f(state, local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f"
    if not _by_value:
        local_t2p_l250_56655f14ae_0 = local_t2p_l250_56655f14ae_0._value if not local_t2p_l250_56655f14ae_0._state else local_t2p_l250_56655f14ae_0.get()
        local_t2p_l251_ee109d0e5e_1 = local_t2p_l251_ee109d0e5e_1._value if not local_t2p_l251_ee109d0e5e_1._state else local_t2p_l251_ee109d0e5e_1.get()
        local_t2p_l252_8ef0626be3_2 = local_t2p_l252_8ef0626be3_2._value if not local_t2p_l252_8ef0626be3_2._state else local_t2p_l252_8ef0626be3_2.get()
        local_t2p_l253_976a7ba71d_3 = local_t2p_l253_976a7ba71d_3._value if not local_t2p_l253_976a7ba71d_3._state else local_t2p_l253_976a7ba71d_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f, unit_2ba5cc3acfc5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l254_9eb1c5a67d_5 = value_5
        value_7 = local_t2p_l254_9eb1c5a67d_5
        value_8 = "setPrototypeOf"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l255_f3b5395029_10 = value_10
        value_12 = local_t2p_l254_9eb1c5a67d_5
        value_13 = local_t2p_l255_f3b5395029_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l256_f6bd75e590_14 = value_14
        value_16 = local_t2p_l256_f6bd75e590_14
        value_17 = local_t2p_l254_9eb1c5a67d_5
        value_18 = local_t2p_l255_f3b5395029_10
        value_19 = local_t2p_l253_976a7ba71d_3
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "ctx", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l253_976a7ba71d_3
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_23, True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "parent", True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "ctx", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_22, value_27], 2)
        local_t2p_l257_5f50f1db47_28 = _Cell(value_28)
        value_30 = local_t2p_l257_5f50f1db47_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_31, True)
        value_33 = value_32
        value_34 = local_t2p_l253_976a7ba71d_3
        value_35 = local_t2p_l250_56655f14ae_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l251_ee109d0e5e_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l252_8ef0626be3_2
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _Cell(value_45)
                value_47 = capture2._value if not capture2._state else capture2.get()
                value_48 = _Cell(value_47)
                return value_41(value_44, value_46, value_48)
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2), (state, capture0, capture1, capture2,))
        value_49 = value_41(value_36, value_38, value_40)
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, local_t2p_l261_2cf8e99793_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
        local_t2p_l260_14554628c3_2 = local_t2p_l260_14554628c3_2._value if not local_t2p_l260_14554628c3_2._state else local_t2p_l260_14554628c3_2.get()
        local_t2p_l261_2cf8e99793_3 = local_t2p_l261_2cf8e99793_3._value if not local_t2p_l261_2cf8e99793_3._state else local_t2p_l261_2cf8e99793_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_72fe351368 = True
    try:
        value_5 = local_t2p_l261_2cf8e99793_3
        value_6 = local_t2p_l258_e93f55970c_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l259_a965fa378c_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l260_14554628c3_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b"
    if not _by_value:
        local_t2p_l297_2848b409cc_1 = local_t2p_l297_2848b409cc_1._value if not local_t2p_l297_2848b409cc_1._state else local_t2p_l297_2848b409cc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1c2e3fea8b = True
    try:
        value_3 = local_t2p_l297_2848b409cc_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1"
    if not _by_value:
        local_t2p_l338_73e917c1d2_0 = local_t2p_l338_73e917c1d2_0._value if not local_t2p_l338_73e917c1d2_0._state else local_t2p_l338_73e917c1d2_0.get()
        local_t2p_l339_697156627f_1 = local_t2p_l339_697156627f_1._value if not local_t2p_l339_697156627f_1._state else local_t2p_l339_697156627f_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1, unit_a28d0c353178, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1 = True
    try:
        value_3 = local_t2p_l339_697156627f_1
        value_4 = local_t2p_l339_697156627f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "pending_5658", value_5, True)
        value_7 = local_t2p_l339_697156627f_1
        value_8 = local_t2p_l338_73e917c1d2_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_1705f765ec), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831"
    if not _by_value:
        local_t2p_l340_8671252379_0 = local_t2p_l340_8671252379_0._value if not local_t2p_l340_8671252379_0._state else local_t2p_l340_8671252379_0.get()
        local_t2p_l341_e05c5baa67_1 = local_t2p_l341_e05c5baa67_1._value if not local_t2p_l341_e05c5baa67_1._state else local_t2p_l341_e05c5baa67_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cbc54d2831 = True
    try:
        value_3 = local_t2p_l341_e05c5baa67_1
        value_4 = local_t2p_l341_e05c5baa67_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "volatileOnly_5316", True)
        local_t2p_l342_b343c6b969_5 = value_5
        value_7 = local_t2p_l342_b343c6b969_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_10 = local_t2p_l341_e05c5baa67_1
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_10, True)
            local_t2p_l343_a5205c3b57_11 = value_11
            value_13 = local_t2p_l343_a5205c3b57_11
            value_14 = "_commitVolatile"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
            local_t2p_l344_14dfc5db96_16 = value_16
            value_18 = local_t2p_l343_a5205c3b57_11
            value_19 = local_t2p_l344_14dfc5db96_16
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
            local_t2p_l345_3f7dd99a61_20 = value_20
            value_22 = local_t2p_l345_3f7dd99a61_20
            value_23 = local_t2p_l343_a5205c3b57_11
            value_24 = local_t2p_l344_14dfc5db96_16
            value_25 = _Vector([], 0)
            local_t2p_l346_6915abd1f2_25 = _Cell(value_25)
            value_27 = local_t2p_l346_6915abd1f2_25
            value_28 = value_27
            value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_28, True)
            value_30 = value_29
            value_9 = value_30
        else:
            value_31 = local_t2p_l342_b343c6b969_5
            value_9 = value_31
        value_32 = value_9
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = _Vector([], 0)
            local_t2p_l347_8684e3be51_35 = _Cell(value_35)
            value_37 = local_t2p_l347_8684e3be51_35
            value_38 = value_37
            value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_38, True)
            value_34 = value_39
        else:
            value_40 = local_t2p_l341_e05c5baa67_1
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, "changes_5057", True)
            value_34 = value_41
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_34, True)
        value_43 = local_t2p_l341_e05c5baa67_1
        value_44 = local_t2p_l340_8671252379_0
        value_45 = _Cell(value_44)
        def value_46(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1(state, capture0, _Cell(argument1))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                return value_46(value_48)
            return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_686b9121b1), (state, capture0,))
        value_49 = value_46(value_45)
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7(state, local_t2p_l413_db0194291d_0, local_t2p_l414_2e85eb511f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7"
    if not _by_value:
        local_t2p_l414_2e85eb511f_1 = local_t2p_l414_2e85eb511f_1._value if not local_t2p_l414_2e85eb511f_1._state else local_t2p_l414_2e85eb511f_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7 = True
    try:
        value_3 = local_t2p_l414_2e85eb511f_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72"
    if not _by_value:
        local_t2p_l444_0c7325cf67_0 = local_t2p_l444_0c7325cf67_0._value if not local_t2p_l444_0c7325cf67_0._state else local_t2p_l444_0c7325cf67_0.get()
        local_t2p_l445_8af2c7bced_1 = local_t2p_l445_8af2c7bced_1._value if not local_t2p_l445_8af2c7bced_1._state else local_t2p_l445_8af2c7bced_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72, unit_51fda80c043a, unit_5286cd2fb179, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72 = True
    try:
        value_3 = local_t2p_l444_0c7325cf67_0
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3, "Entry", True)
        local_t2p_l446_a340583acc_4 = value_4
        value_6 = local_t2p_l446_a340583acc_4
        value_7 = "merge"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l447_55e12650b7_9 = value_9
        value_11 = local_t2p_l446_a340583acc_4
        value_12 = local_t2p_l447_55e12650b7_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l448_5962b1b3fa_13 = value_13
        value_15 = local_t2p_l448_5962b1b3fa_13
        value_16 = local_t2p_l446_a340583acc_4
        value_17 = local_t2p_l447_55e12650b7_9
        value_18 = local_t2p_l445_8af2c7bced_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "options", True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l445_8af2c7bced_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "options_4565", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_21, value_24], 2)
        local_t2p_l449_a4336b834a_25 = _Cell(value_25)
        value_27 = local_t2p_l449_a4336b834a_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l445_8af2c7bced_1
        value_32 = local_t2p_l444_0c7325cf67_0
        value_33 = _Cell(value_32)
        def value_34(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632(state, capture0, _Cell(argument1))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _Cell(value_35)
                return value_34(value_36)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632), (state, capture0,))
        value_37 = value_34(value_33)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1(state, local_t2p_l477_c38470c0d3_0, local_t2p_l478_ae37251f97_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1"
    if not _by_value:
        local_t2p_l477_c38470c0d3_0 = local_t2p_l477_c38470c0d3_0._value if not local_t2p_l477_c38470c0d3_0._state else local_t2p_l477_c38470c0d3_0.get()
        local_t2p_l478_ae37251f97_1 = local_t2p_l478_ae37251f97_1._value if not local_t2p_l478_ae37251f97_1._state else local_t2p_l478_ae37251f97_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fa875b5d1 = True
    try:
        value_3 = local_t2p_l478_ae37251f97_1
        value_4 = local_t2p_l478_ae37251f97_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:4597:4611:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l478_ae37251f97_1
        value_8 = local_t2p_l477_c38470c0d3_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e(state, local_t2p_l608_0813a5c274_0, local_t2p_l609_8eb6f84026_1, local_t2p_l610_8fcb7e5587_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e"
    if not _by_value:
        local_t2p_l608_0813a5c274_0 = local_t2p_l608_0813a5c274_0._value if not local_t2p_l608_0813a5c274_0._state else local_t2p_l608_0813a5c274_0.get()
        local_t2p_l609_8eb6f84026_1 = local_t2p_l609_8eb6f84026_1._value if not local_t2p_l609_8eb6f84026_1._state else local_t2p_l609_8eb6f84026_1.get()
        local_t2p_l610_8fcb7e5587_2 = local_t2p_l610_8fcb7e5587_2._value if not local_t2p_l610_8fcb7e5587_2._state else local_t2p_l610_8fcb7e5587_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e, unit_51fda80c043a, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_c54be8c51e = True
    try:
        value_4 = local_t2p_l608_0813a5c274_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l609_8eb6f84026_1
        value_7 = local_t2p_l610_8fcb7e5587_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1"
    if not _by_value:
        local_t2p_l791_77a3dcc44d_0 = local_t2p_l791_77a3dcc44d_0._value if not local_t2p_l791_77a3dcc44d_0._state else local_t2p_l791_77a3dcc44d_0.get()
        local_t2p_l792_e80decd9ae_1 = local_t2p_l792_e80decd9ae_1._value if not local_t2p_l792_e80decd9ae_1._state else local_t2p_l792_e80decd9ae_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f7e7c29e1 = True
    try:
        value_3 = local_t2p_l792_e80decd9ae_1
        value_4 = local_t2p_l791_77a3dcc44d_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895(state, local_t2p_l795_04ea3e215e_0, local_t2p_l796_5bc983b448_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895"
    if not _by_value:
        local_t2p_l795_04ea3e215e_0 = local_t2p_l795_04ea3e215e_0._value if not local_t2p_l795_04ea3e215e_0._state else local_t2p_l795_04ea3e215e_0.get()
        local_t2p_l796_5bc983b448_1 = local_t2p_l796_5bc983b448_1._value if not local_t2p_l796_5bc983b448_1._state else local_t2p_l796_5bc983b448_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_87b5765895 = True
    try:
        value_3 = local_t2p_l796_5bc983b448_1
        value_4 = local_t2p_l795_04ea3e215e_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_473bb5e3fc), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb(state, local_t2p_l824_24222d541b_0, local_t2p_l825_ee2860b1a6_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb"
    if not _by_value:
        local_t2p_l824_24222d541b_0 = local_t2p_l824_24222d541b_0._value if not local_t2p_l824_24222d541b_0._state else local_t2p_l824_24222d541b_0.get()
        local_t2p_l825_ee2860b1a6_1 = local_t2p_l825_ee2860b1a6_1._value if not local_t2p_l825_ee2860b1a6_1._state else local_t2p_l825_ee2860b1a6_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cecb00b4fb = True
    try:
        value_3 = local_t2p_l825_ee2860b1a6_1
        value_4 = local_t2p_l825_ee2860b1a6_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l824_24222d541b_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_59e67725d3), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89(state, local_t2p_l833_1647a4a6e9_0, local_t2p_l834_20f6b72b5c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89"
    if not _by_value:
        local_t2p_l833_1647a4a6e9_0 = local_t2p_l833_1647a4a6e9_0._value if not local_t2p_l833_1647a4a6e9_0._state else local_t2p_l833_1647a4a6e9_0.get()
        local_t2p_l834_20f6b72b5c_1 = local_t2p_l834_20f6b72b5c_1._value if not local_t2p_l834_20f6b72b5c_1._state else local_t2p_l834_20f6b72b5c_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89, unit_5050791fda55, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4fd19afe89 = True
    try:
        value_3 = local_t2p_l834_20f6b72b5c_1
        value_4 = local_t2p_l834_20f6b72b5c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "plugin_9844", value_5, True)
        value_7 = local_t2p_l834_20f6b72b5c_1
        value_8 = local_t2p_l833_1647a4a6e9_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_8ba50b26e1), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc"
    if not _by_value:
        local_t2p_l845_203952d32f_0 = local_t2p_l845_203952d32f_0._value if not local_t2p_l845_203952d32f_0._state else local_t2p_l845_203952d32f_0.get()
        local_t2p_l846_4f06959680_1 = local_t2p_l846_4f06959680_1._value if not local_t2p_l846_4f06959680_1._state else local_t2p_l846_4f06959680_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc, unit_51fda80c043a, unit_61a42b034eaa, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c0c0d85ccc = True
    try:
        value_3 = local_t2p_l846_4f06959680_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l847_6e7a22aa7c_4 = value_4
        value_6 = local_t2p_l847_6e7a22aa7c_4
        value_7 = "_reportImport"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l848_a567c30fd7_9 = value_9
        value_11 = local_t2p_l847_6e7a22aa7c_4
        value_12 = local_t2p_l848_a567c30fd7_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l849_f06c4e3c00_13 = value_13
        value_15 = local_t2p_l849_f06c4e3c00_13
        value_16 = local_t2p_l847_6e7a22aa7c_4
        value_17 = local_t2p_l848_a567c30fd7_9
        value_18 = local_t2p_l846_4f06959680_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "error_9774", True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l850_0b696ecda2_21 = _Cell(value_21)
        value_23 = local_t2p_l850_0b696ecda2_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_24, True)
        value_26 = value_25
        value_27 = local_t2p_l846_4f06959680_1
        value_28 = local_t2p_l845_203952d32f_0
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1(state, capture0, _Cell(argument1))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_33, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261(state, local_t2p_l857_d26d744a14_0, local_t2p_l858_b94bc366e1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261"
    if not _by_value:
        local_t2p_l857_d26d744a14_0 = local_t2p_l857_d26d744a14_0._value if not local_t2p_l857_d26d744a14_0._state else local_t2p_l857_d26d744a14_0.get()
        local_t2p_l858_b94bc366e1_1 = local_t2p_l858_b94bc366e1_1._value if not local_t2p_l858_b94bc366e1_1._state else local_t2p_l858_b94bc366e1_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2f6b115261 = True
    try:
        value_3 = local_t2p_l858_b94bc366e1_1
        value_4 = local_t2p_l858_b94bc366e1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        local_t2p_l859_766004e18a_5 = value_5
        value_7 = local_t2p_l858_b94bc366e1_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_7, "moduleNamespace_9633", True)
        value_9 = local_t2p_l859_766004e18a_5
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_8, value_9, True)
        value_11 = local_t2p_l859_766004e18a_5
        value_12 = value_11
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l858_b94bc366e1_1
        value_15 = local_t2p_l857_d26d744a14_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_b492fb241c), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b(state, local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b"
    if not _by_value:
        local_t2p_l876_47a0f54ff9_0 = local_t2p_l876_47a0f54ff9_0._value if not local_t2p_l876_47a0f54ff9_0._state else local_t2p_l876_47a0f54ff9_0.get()
        local_t2p_l877_419d30831f_1 = local_t2p_l877_419d30831f_1._value if not local_t2p_l877_419d30831f_1._state else local_t2p_l877_419d30831f_1.get()
        local_t2p_l878_8a378dbd45_2 = local_t2p_l878_8a378dbd45_2._value if not local_t2p_l878_8a378dbd45_2._state else local_t2p_l878_8a378dbd45_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1adacd519b = True
    try:
        value_4 = local_t2p_l877_419d30831f_1
        value_5 = local_t2p_l878_8a378dbd45_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l879_00509f165a_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l879_00509f165a_6
                value_11 = local_t2p_l876_47a0f54ff9_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l880_52670afae0_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l879_00509f165a_6
                    value_20 = local_t2p_l880_52670afae0_17._value if not local_t2p_l880_52670afae0_17._state else local_t2p_l880_52670afae0_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l879_00509f165a_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value
