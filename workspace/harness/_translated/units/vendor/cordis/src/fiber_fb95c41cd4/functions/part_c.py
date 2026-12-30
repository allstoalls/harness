# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40"
    if not _by_value:
        local_t2p_l131_8161343142_0 = local_t2p_l131_8161343142_0._value if not local_t2p_l131_8161343142_0._state else local_t2p_l131_8161343142_0.get()
        local_t2p_l134_a802cd0be7_3 = local_t2p_l134_a802cd0be7_3._value if not local_t2p_l134_a802cd0be7_3._state else local_t2p_l134_a802cd0be7_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a0a667bbea49, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40 = True
    try:
        value_5 = local_t2p_l134_a802cd0be7_3
        local_t2p_l135_096085a258_5 = value_5
        value_7 = local_t2p_l135_096085a258_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = _Vector([], 0)
            local_t2p_l136_ae846fa7aa_11 = _Cell(value_11)
            value_13 = local_t2p_l136_ae846fa7aa_11
            value_14 = value_13
            value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_14, True)
            value_10 = value_15
        else:
            value_16 = local_t2p_l135_096085a258_5
            value_10 = value_16
        value_17 = value_10
        local_t2p_l137_81d478ef98_17 = value_17
        value_19 = local_t2p_l137_81d478ef98_17
        local_t2p_l138_ca7e7b6362_19 = value_19
        value_21 = local_t2p_l138_ca7e7b6362_19
        value_22 = "map"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l139_5521bc3a57_24 = value_24
        value_26 = local_t2p_l138_ca7e7b6362_19
        value_27 = local_t2p_l139_5521bc3a57_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l140_e536a2cffc_28 = value_28
        value_30 = local_t2p_l140_e536a2cffc_28
        value_31 = local_t2p_l138_ca7e7b6362_19
        value_32 = local_t2p_l139_5521bc3a57_24
        value_33 = local_t2p_l131_8161343142_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_38, True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_40], 1)
        local_t2p_l141_870182163f_41 = _Cell(value_41)
        value_43 = local_t2p_l141_870182163f_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_44, True)
        value_46 = value_45
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0"
    if not _by_value:
        local_t2p_l181_d33c509333_0 = local_t2p_l181_d33c509333_0._value if not local_t2p_l181_d33c509333_0._state else local_t2p_l181_d33c509333_0.get()
        local_t2p_l182_cadb927072_1 = local_t2p_l182_cadb927072_1._value if not local_t2p_l182_cadb927072_1._state else local_t2p_l182_cadb927072_1.get()
        local_t2p_l183_c8ce4b4dfb_2 = local_t2p_l183_c8ce4b4dfb_2._value if not local_t2p_l183_c8ce4b4dfb_2._state else local_t2p_l183_c8ce4b4dfb_2.get()
        local_t2p_l184_b59a86a168_3 = local_t2p_l184_b59a86a168_3._value if not local_t2p_l184_b59a86a168_3._state else local_t2p_l184_b59a86a168_3.get()
        local_t2p_l185_cf50a3ed13_4 = local_t2p_l185_cf50a3ed13_4._value if not local_t2p_l185_cf50a3ed13_4._state else local_t2p_l185_cf50a3ed13_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5af20307eeeb, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0 = True
    try:
        value_6 = local_t2p_l183_c8ce4b4dfb_2
        value_7 = local_t2p_l182_cadb927072_1
        value_8 = "invalid config:\n"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = local_t2p_l184_b59a86a168_3
        local_t2p_l186_9ff616a9ae_10 = value_10
        value_12 = local_t2p_l186_9ff616a9ae_10
        value_13 = "map"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l187_a8ac76b31e_15 = value_15
        value_17 = local_t2p_l186_9ff616a9ae_10
        value_18 = local_t2p_l187_a8ac76b31e_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l188_42f5e9db0d_19 = value_19
        value_21 = local_t2p_l188_42f5e9db0d_19
        value_22 = local_t2p_l186_9ff616a9ae_10
        value_23 = local_t2p_l187_a8ac76b31e_15
        value_24 = local_t2p_l181_d33c509333_0
        value_25 = _Cell(value_24)
        def value_26(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                return value_26(value_28)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c), (state, capture0,))
        value_29 = value_26(value_25)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l189_8a5c294126_32 = _Cell(value_32)
        value_34 = local_t2p_l189_8a5c294126_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_35, True)
        value_37 = value_36
        local_t2p_l190_f685e4f0ec_37 = value_37
        value_39 = local_t2p_l190_f685e4f0ec_37
        value_40 = "join"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l191_cb775d94fb_42 = value_42
        value_44 = local_t2p_l190_f685e4f0ec_37
        value_45 = local_t2p_l191_cb775d94fb_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l192_b4c235048b_46 = value_46
        value_48 = local_t2p_l192_b4c235048b_46
        value_49 = local_t2p_l190_f685e4f0ec_37
        value_50 = local_t2p_l191_cb775d94fb_42
        value_51 = "\n"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l193_447a231ebb_54 = _Cell(value_54)
        value_56 = local_t2p_l193_447a231ebb_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_57, True)
        value_59 = value_58
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_59, True)
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_61], 1)
        local_t2p_l194_cfeac37c04_62 = _Cell(value_62)
        value_64 = local_t2p_l194_cfeac37c04_62
        value_65 = value_64
        value_66 = local_t2p_l185_cf50a3ed13_4
        value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_6, value_7, value_65, value_66, True)
        value_68 = local_t2p_l182_cadb927072_1
        value_69 = local_t2p_l184_b59a86a168_3
        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_68, "issues", value_69, True)
        value_71 = local_t2p_l182_cadb927072_1
        value_72 = "ValidationError"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_71, "name", value_73, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a"
    if not _by_value:
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_12_8a9333690a = True
    try:
        value_3 = local_t2p_l259_a965fa378c_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "state", True)
        value_5 = 2.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c"
    if not _by_value:
        local_t2p_l270_e75ef8568a_0 = local_t2p_l270_e75ef8568a_0._value if not local_t2p_l270_e75ef8568a_0._state else local_t2p_l270_e75ef8568a_0.get()
        local_t2p_l271_bf8de92c10_1 = local_t2p_l271_bf8de92c10_1._value if not local_t2p_l271_bf8de92c10_1._state else local_t2p_l271_bf8de92c10_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c, unit_a0a667bbea49
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1328_86e69f513c = True
    try:
        value_4 = local_t2p_l270_e75ef8568a_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l271_bf8de92c10_1
        value_7 = unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3, local_t2p_l449_a4336b834a_4, local_t2p_l450_ac16e4845a_5, local_t2p_l451_be64301109_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa"
    if not _by_value:
        local_t2p_l451_be64301109_6 = local_t2p_l451_be64301109_6._value if not local_t2p_l451_be64301109_6._state else local_t2p_l451_be64301109_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa = True
    try:
        value_8 = local_t2p_l451_be64301109_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5, local_t2p_l458_738c2d6f83_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b"
    if not _by_value:
        local_t2p_l452_bb5b1c697e_0 = local_t2p_l452_bb5b1c697e_0._value if not local_t2p_l452_bb5b1c697e_0._state else local_t2p_l452_bb5b1c697e_0.get()
        local_t2p_l453_89415d9cf4_1 = local_t2p_l453_89415d9cf4_1._value if not local_t2p_l453_89415d9cf4_1._state else local_t2p_l453_89415d9cf4_1.get()
        local_t2p_l454_5c168e2a85_2 = local_t2p_l454_5c168e2a85_2._value if not local_t2p_l454_5c168e2a85_2._state else local_t2p_l454_5c168e2a85_2.get()
        local_t2p_l455_0676711305_3 = local_t2p_l455_0676711305_3._value if not local_t2p_l455_0676711305_3._state else local_t2p_l455_0676711305_3.get()
        local_t2p_l456_b9221b7e47_4 = local_t2p_l456_b9221b7e47_4._value if not local_t2p_l456_b9221b7e47_4._state else local_t2p_l456_b9221b7e47_4.get()
        local_t2p_l457_5c93c63624_5 = local_t2p_l457_5c93c63624_5._value if not local_t2p_l457_5c93c63624_5._state else local_t2p_l457_5c93c63624_5.get()
        local_t2p_l458_738c2d6f83_6 = local_t2p_l458_738c2d6f83_6._value if not local_t2p_l458_738c2d6f83_6._state else local_t2p_l458_738c2d6f83_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b, unit_a28d0c353178, unit_a3f5c78ce292, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b = True
    try:
        value_8 = local_t2p_l458_738c2d6f83_6
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = local_t2p_l458_738c2d6f83_6
            value_12 = local_t2p_l452_bb5b1c697e_0
            value_13 = _Cell(value_12)
            value_14 = local_t2p_l453_89415d9cf4_1
            value_15 = _Cell(value_14)
            value_16 = local_t2p_l454_5c168e2a85_2
            value_17 = _Cell(value_16)
            value_18 = local_t2p_l455_0676711305_3
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l456_b9221b7e47_4
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l457_5c93c63624_5
            value_23 = _Cell(value_22)
            def value_24(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6):
                    return fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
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
                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_158_2a8e9885aa), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_39 = value_24(value_13, value_15, value_17, value_19, value_21, value_23)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_39, True)
        else:
            value_41 = local_t2p_l458_738c2d6f83_6
            value_42 = local_t2p_l452_bb5b1c697e_0
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l453_89415d9cf4_1
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l454_5c168e2a85_2
            value_47 = _Cell(value_46)
            value_48 = local_t2p_l455_0676711305_3
            value_49 = _Cell(value_48)
            value_50 = local_t2p_l456_b9221b7e47_4
            value_51 = _Cell(value_50)
            value_52 = local_t2p_l457_5c93c63624_5
            value_53 = _Cell(value_52)
            def value_54(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6):
                    return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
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
                return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_158_fbce4cbe3d), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_69 = value_54(value_43, value_45, value_47, value_49, value_51, value_53)
            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_41, value_69, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l610_8fcb7e5587_4, local_t2p_l611_023b6f0a0f_5, local_t2p_l612_762577214f_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b"
    if not _by_value:
        local_t2p_l606_548bfca67e_0 = local_t2p_l606_548bfca67e_0._value if not local_t2p_l606_548bfca67e_0._state else local_t2p_l606_548bfca67e_0.get()
        local_t2p_l607_d1388aeabe_1 = local_t2p_l607_d1388aeabe_1._value if not local_t2p_l607_d1388aeabe_1._state else local_t2p_l607_d1388aeabe_1.get()
        local_t2p_l608_0813a5c274_2 = local_t2p_l608_0813a5c274_2._value if not local_t2p_l608_0813a5c274_2._state else local_t2p_l608_0813a5c274_2.get()
        local_t2p_l609_8eb6f84026_3 = local_t2p_l609_8eb6f84026_3._value if not local_t2p_l609_8eb6f84026_3._state else local_t2p_l609_8eb6f84026_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b, unit_2f3b6f3333d2, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "task", True, True)
        local_t2p_l613_d8b1291d46_8 = value_8
        value_10 = local_t2p_l608_0813a5c274_2
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l609_8eb6f84026_3
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
            raise _Return(value_14)
        else:
            pass
        value_15 = True
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        local_t2p_l614_a15f3c9119_16 = value_16
        value_18 = local_t2p_l608_0813a5c274_2
        value_19 = local_t2p_l614_a15f3c9119_16
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_19, True)
        value_21 = local_t2p_l614_a15f3c9119_16
        value_22 = value_21
        value_23 = value_22
        value_24 = local_t2p_l613_d8b1291d46_8
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_25, True)
        value_27 = local_t2p_l607_d1388aeabe_1
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        local_t2p_l615_35d3ad9da5_28 = value_28
        value_30 = local_t2p_l615_35d3ad9da5_28
        value_31 = "splice"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l616_95e6760c10_33 = value_33
        value_35 = local_t2p_l615_35d3ad9da5_28
        value_36 = local_t2p_l616_95e6760c10_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l617_d121c3d9aa_37 = value_37
        value_39 = local_t2p_l617_d121c3d9aa_37
        value_40 = local_t2p_l615_35d3ad9da5_28
        value_41 = local_t2p_l616_95e6760c10_33
        value_42 = 0.0
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l618_d76d2823e2_45 = _Cell(value_45)
        value_47 = local_t2p_l618_d76d2823e2_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_48, True)
        value_50 = value_49
        local_t2p_l619_1075a75d17_50 = value_50
        value_52 = local_t2p_l619_1075a75d17_50
        value_53 = "reverse"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l620_e3a4465859_55 = value_55
        value_57 = local_t2p_l619_1075a75d17_50
        value_58 = local_t2p_l620_e3a4465859_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l621_978a7447ec_59 = value_59
        value_61 = local_t2p_l621_978a7447ec_59
        value_62 = local_t2p_l619_1075a75d17_50
        value_63 = local_t2p_l620_e3a4465859_55
        value_64 = _Vector([], 0)
        local_t2p_l622_45ac3b43a3_64 = _Cell(value_64)
        value_66 = local_t2p_l622_45ac3b43a3_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_67, True)
        value_69 = value_68
        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_69, True)
        local_t2p_l623_9ee99d117b_70 = value_70
        value_72 = local_t2p_l623_9ee99d117b_70
        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_72, 0.0, True)
        local_t2p_l624_a8286437f2_73 = value_73
        value_75 = None
        try:
            try:
                while True:
                    value_77 = local_t2p_l624_a8286437f2_73
                    value_78 = value_77 >= 0.0
                    value_79 = value_78
                    if not value_79:
                        break
                    try:
                        def value_80():
                            nonlocal local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l624_a8286437f2_73
                            value_81 = local_t2p_l623_9ee99d117b_70
                            value_82 = local_t2p_l624_a8286437f2_73
                            value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_81, value_82, True)
                            local_t2p_l625_0c37b66775_83 = value_83
                            value_85 = local_t2p_l613_d8b1291d46_8
                            value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
                            value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_86, True)
                            if value_87:
                                value_88 = local_t2p_l613_d8b1291d46_8
                                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
                                local_t2p_l626_61cc1c48af_89 = value_89
                                value_91 = local_t2p_l626_61cc1c48af_89
                                value_92 = "then"
                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_91, value_93, True)
                                local_t2p_l627_ec02110cf1_94 = value_94
                                value_96 = local_t2p_l626_61cc1c48af_89
                                value_97 = local_t2p_l627_ec02110cf1_94
                                value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_96, value_97, True)
                                local_t2p_l628_7e537a3793_98 = value_98
                                value_100 = local_t2p_l628_7e537a3793_98
                                value_101 = local_t2p_l626_61cc1c48af_89
                                value_102 = local_t2p_l627_ec02110cf1_94
                                value_103 = local_t2p_l606_548bfca67e_0
                                value_104 = _Cell(value_103)
                                value_105 = local_t2p_l625_0c37b66775_83
                                value_106 = _Cell(value_105)
                                def value_107(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_108 = capture0._value if not capture0._state else capture0.get()
                                        value_109 = _Cell(value_108)
                                        value_110 = capture1._value if not capture1._state else capture1.get()
                                        value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                                        value_112 = _Cell(value_111)
                                        return value_107(value_109, value_112)
                                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_1765_dc649a4e03), (state, capture0, capture1,))
                                value_113 = value_107(value_104, value_106)
                                value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_113, True)
                                value_115 = _Cell(value_114)
                                value_116 = _Vector([value_115], 1)
                                local_t2p_l629_84820646ce_116 = _Cell(value_116)
                                value_118 = local_t2p_l629_84820646ce_116
                                value_119 = value_118
                                value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_100, value_101, value_102, value_119, True)
                                value_121 = value_120
                                local_t2p_l630_3cf3c6f06c_121 = value_121
                                value_123 = local_t2p_l613_d8b1291d46_8
                                value_124 = local_t2p_l630_3cf3c6f06c_121
                                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_123, value_124, True)
                                value_126 = local_t2p_l630_3cf3c6f06c_121
                                value_127 = value_126
                                value_128 = value_127
                            else:
                                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                                local_t2p_l631_a651988f89_129 = value_129
                                value_131 = local_t2p_l631_a651988f89_129
                                def value_132():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_132()
                                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_66ecf02c5a), (state, ))
                                value_133 = value_132()
                                value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_fiber_ts:4809", "runDisposable", 1.0, "", True, True, value_133, True)
                                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_136 = local_t2p_l625_0c37b66775_83
                                value_137 = _Cell(value_136)
                                value_138 = _Vector([value_137], 1)
                                local_t2p_l632_8be0073996_138 = _Cell(value_138)
                                value_140 = local_t2p_l632_8be0073996_138
                                value_141 = value_140
                                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_134, value_135, value_141, "runDisposable", True, True)
                                value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_142, True)
                                value_144 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                                value_144 = value_144._value if not value_144._state else value_144.get()
                                value_145 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_144, "isObject", "isObject", True)
                                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_147 = local_t2p_l631_a651988f89_129
                                value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
                                value_149 = _Cell(value_148)
                                value_150 = _Vector([value_149], 1)
                                local_t2p_l633_e0a42c7c9f_150 = _Cell(value_150)
                                value_152 = local_t2p_l633_e0a42c7c9f_150
                                value_153 = value_152
                                value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_145, value_146, value_153, "isObject", True, True)
                                local_t2p_l634_a026369f9e_154 = value_154
                                value_156 = local_t2p_l634_a026369f9e_154
                                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156, True)
                                if value_157:
                                    value_159 = local_t2p_l631_a651988f89_129
                                    value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
                                    value_161 = "then"
                                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                    value_163 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_160, value_162, True)
                                    value_164 = value_163
                                    value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
                                    value_158 = value_165
                                else:
                                    value_166 = local_t2p_l634_a026369f9e_154
                                    value_158 = value_166
                                value_167 = value_158
                                value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
                                if value_168:
                                    value_169 = local_t2p_l631_a651988f89_129
                                    value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169, True)
                                    local_t2p_l635_82f0ee5a18_170 = value_170
                                    value_172 = local_t2p_l613_d8b1291d46_8
                                    value_173 = local_t2p_l635_82f0ee5a18_170
                                    value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_172, value_173, True)
                                    value_175 = local_t2p_l635_82f0ee5a18_170
                                    value_176 = value_175
                                    value_177 = value_176
                                else:
                                    pass
                        value_80()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_178():
                            nonlocal local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l624_a8286437f2_73
                            value_179 = local_t2p_l623_9ee99d117b_70
                            value_180 = local_t2p_l624_a8286437f2_73
                            value_181 = value_180 + 1.0
                            value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_179, value_181, True)
                            local_t2p_l624_a8286437f2_73 = value_182
                        value_178()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_76:
                if value_76.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l636_6650c94c34_182 = _Cell(value_76.value)
                    value_184 = None
                    try:
                        try:
                            def value_186():
                                nonlocal local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l624_a8286437f2_73
                                value_187 = local_t2p_l623_9ee99d117b_70
                                value_188 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_187, True)
                            value_186()
                        except _Thrown as value_185:
                            if value_185.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l637_47b830c661_188 = _Cell(value_185.value)
                            else:
                                raise
                    except BaseException as value_185:
                        value_184 = value_185
                    if not isinstance(value_184, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_184):
                                pass
                        except BaseException as value_185:
                            value_184 = value_185
                    if value_184 is not None:
                        raise value_184
                    value_190 = local_t2p_l636_6650c94c34_182._value if not local_t2p_l636_6650c94c34_182._state else local_t2p_l636_6650c94c34_182.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_190, True)
                else:
                    raise
        except BaseException as value_76:
            value_75 = value_76
        if not isinstance(value_75, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_75):
                    value_191 = local_t2p_l623_9ee99d117b_70
                    value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_191, True)
            except BaseException as value_76:
                value_75 = value_76
        if value_75 is not None:
            raise value_75
        value_193 = local_t2p_l613_d8b1291d46_8
        value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
        local_t2p_l638_6444e06f1d_194 = value_194
        value_196 = local_t2p_l609_8eb6f84026_3
        value_197 = local_t2p_l638_6444e06f1d_194
        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_196, value_197, True)
        value_199 = local_t2p_l638_6444e06f1d_194
        value_200 = value_199
        value_201 = value_200
        raise _Return(value_201)
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_202)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2(state, local_t2p_l679_59386d15de_0, local_t2p_l680_60d4bff0cf_1, local_t2p_l681_68a5fc9c41_2, local_t2p_l682_ba80ab6d2f_3, local_t2p_l683_80b808841d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2"
    if not _by_value:
        local_t2p_l679_59386d15de_0 = local_t2p_l679_59386d15de_0._value if not local_t2p_l679_59386d15de_0._state else local_t2p_l679_59386d15de_0.get()
        local_t2p_l680_60d4bff0cf_1 = local_t2p_l680_60d4bff0cf_1._value if not local_t2p_l680_60d4bff0cf_1._state else local_t2p_l680_60d4bff0cf_1.get()
        local_t2p_l681_68a5fc9c41_2 = local_t2p_l681_68a5fc9c41_2._value if not local_t2p_l681_68a5fc9c41_2._state else local_t2p_l681_68a5fc9c41_2.get()
        local_t2p_l683_80b808841d_4 = local_t2p_l683_80b808841d_4._value if not local_t2p_l683_80b808841d_4._state else local_t2p_l683_80b808841d_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2 = True
    try:
        value_6 = local_t2p_l679_59386d15de_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l683_80b808841d_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l680_60d4bff0cf_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l681_68a5fc9c41_2
        value_13 = _Cell(value_12)
        value_14 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_18614__718c038a2d(state, value_7, value_9, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d(state, local_t2p_l731_e461b371ea_0, local_t2p_l732_e28acc78b3_1, local_t2p_l733_6213e045f8_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d"
    if not _by_value:
        local_t2p_l733_6213e045f8_2 = local_t2p_l733_6213e045f8_2._value if not local_t2p_l733_6213e045f8_2._state else local_t2p_l733_6213e045f8_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_a90005d57d = True
    try:
        value_4 = local_t2p_l733_6213e045f8_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, local_t2p_l766_b9767ceb6a_4, local_t2p_l767_4e0b331f2b_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4"
    if not _by_value:
        local_t2p_l762_958dc011ef_0 = local_t2p_l762_958dc011ef_0._value if not local_t2p_l762_958dc011ef_0._state else local_t2p_l762_958dc011ef_0.get()
        local_t2p_l763_8a8c0ae1d2_1 = local_t2p_l763_8a8c0ae1d2_1._value if not local_t2p_l763_8a8c0ae1d2_1._state else local_t2p_l763_8a8c0ae1d2_1.get()
        local_t2p_l767_4e0b331f2b_5 = local_t2p_l767_4e0b331f2b_5._value if not local_t2p_l767_4e0b331f2b_5._state else local_t2p_l767_4e0b331f2b_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4, unit_46d50e75275d, unit_514c3ba0a3be, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4 = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l768_78a200b398_7 = value_7
        value_9 = local_t2p_l768_78a200b398_7
        value_10 = "resolve"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l769_9461ad846f_12 = value_12
        value_14 = local_t2p_l768_78a200b398_7
        value_15 = local_t2p_l769_9461ad846f_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l770_844ab64cac_16 = value_16
        value_18 = local_t2p_l770_844ab64cac_16
        value_19 = local_t2p_l768_78a200b398_7
        value_20 = local_t2p_l769_9461ad846f_12
        value_21 = local_t2p_l767_4e0b331f2b_5
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l771_ef86241590_23 = _Cell(value_23)
        value_25 = local_t2p_l771_ef86241590_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        local_t2p_l772_01e028b4d2_28 = value_28
        value_30 = local_t2p_l772_01e028b4d2_28
        value_31 = "then"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l773_25a2d54c13_33 = value_33
        value_35 = local_t2p_l772_01e028b4d2_28
        value_36 = local_t2p_l773_25a2d54c13_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l774_f1bfee5ad1_37 = value_37
        value_39 = local_t2p_l774_f1bfee5ad1_37
        value_40 = local_t2p_l772_01e028b4d2_28
        value_41 = local_t2p_l773_25a2d54c13_33
        value_42 = local_t2p_l762_958dc011ef_0
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l763_8a8c0ae1d2_1
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _Cell(value_49)
                return value_46(value_48, value_50)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_1893_413ea11b7c), (state, capture0, capture1,))
        value_51 = value_46(value_43, value_45)
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_51, True)
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l763_8a8c0ae1d2_1
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l762_958dc011ef_0
        value_57 = _Cell(value_56)
        def value_58(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                value_61 = capture1._value if not capture1._state else capture1.get()
                value_62 = _Cell(value_61)
                return value_58(value_60, value_62)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_eb3769efeb), (state, capture0, capture1,))
        value_63 = value_58(value_55, value_57)
        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 1.0, value_63, True)
        value_65 = _Cell(value_64)
        value_66 = _Vector([value_53, value_65], 2)
        local_t2p_l775_706758f197_66 = _Cell(value_66)
        value_68 = local_t2p_l775_706758f197_66
        value_69 = value_68
        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_69, True)
        value_71 = value_70
        return value_71
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029(state, local_t2p_l776_8a3d472d54_0, local_t2p_l777_73013fae5a_1, local_t2p_l778_53aa33fb10_2, local_t2p_l779_c8c1da2317_3, local_t2p_l780_fbfd6948bc_4, local_t2p_l781_c47e86511d_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029"
    if not _by_value:
        local_t2p_l776_8a3d472d54_0 = local_t2p_l776_8a3d472d54_0._value if not local_t2p_l776_8a3d472d54_0._state else local_t2p_l776_8a3d472d54_0.get()
        local_t2p_l777_73013fae5a_1 = local_t2p_l777_73013fae5a_1._value if not local_t2p_l777_73013fae5a_1._state else local_t2p_l777_73013fae5a_1.get()
        local_t2p_l778_53aa33fb10_2 = local_t2p_l778_53aa33fb10_2._value if not local_t2p_l778_53aa33fb10_2._state else local_t2p_l778_53aa33fb10_2.get()
        local_t2p_l779_c8c1da2317_3 = local_t2p_l779_c8c1da2317_3._value if not local_t2p_l779_c8c1da2317_3._state else local_t2p_l779_c8c1da2317_3.get()
        local_t2p_l781_c47e86511d_5 = local_t2p_l781_c47e86511d_5._value if not local_t2p_l781_c47e86511d_5._state else local_t2p_l781_c47e86511d_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029 = True
    try:
        value_7 = local_t2p_l776_8a3d472d54_0
        value_8 = local_t2p_l777_73013fae5a_1
        value_9 = local_t2p_l781_c47e86511d_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l778_53aa33fb10_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l779_c8c1da2317_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l781_c47e86511d_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_vendor_cordis_src_fiber_ts_t2p_fn_18851__5b497473e4(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb(state, local_t2p_l929_04d031ed53_0, local_t2p_l930_8fc8a77fd2_1, local_t2p_l931_ee078de018_2, local_t2p_l932_91bedf4b7a_3, local_t2p_l933_33669da8e1_4, local_t2p_l934_aad8be63d6_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb"
    if not _by_value:
        local_t2p_l930_8fc8a77fd2_1 = local_t2p_l930_8fc8a77fd2_1._value if not local_t2p_l930_8fc8a77fd2_1._state else local_t2p_l930_8fc8a77fd2_1.get()
        local_t2p_l934_aad8be63d6_5 = local_t2p_l934_aad8be63d6_5._value if not local_t2p_l934_aad8be63d6_5._state else local_t2p_l934_aad8be63d6_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21287__6320f4e7bb = True
    try:
        value_7 = local_t2p_l930_8fc8a77fd2_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "logger", True)
        local_t2p_l935_a115a2bb49_9 = value_9
        value_11 = local_t2p_l935_a115a2bb49_9
        value_12 = "error"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l936_06c9f58fca_14 = value_14
        value_16 = local_t2p_l935_a115a2bb49_9
        value_17 = local_t2p_l936_06c9f58fca_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l937_05a72c8605_18 = value_18
        value_20 = local_t2p_l937_05a72c8605_18
        value_21 = local_t2p_l935_a115a2bb49_9
        value_22 = local_t2p_l936_06c9f58fca_14
        value_23 = local_t2p_l934_aad8be63d6_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l938_4acf75f896_25 = _Cell(value_25)
        value_27 = local_t2p_l938_4acf75f896_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece(state, local_t2p_l1137_12b0df9f81_0, local_t2p_l1138_803c20f5a9_1, local_t2p_l1139_adc0719576_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece"
    if not _by_value:
        local_t2p_l1137_12b0df9f81_0 = local_t2p_l1137_12b0df9f81_0._value if not local_t2p_l1137_12b0df9f81_0._state else local_t2p_l1137_12b0df9f81_0.get()
        local_t2p_l1138_803c20f5a9_1 = local_t2p_l1138_803c20f5a9_1._value if not local_t2p_l1138_803c20f5a9_1._state else local_t2p_l1138_803c20f5a9_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece, unit_065c0f55de4e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2180_c8df38cece = True
    try:
        value_4 = local_t2p_l1137_12b0df9f81_0
        value_5 = local_t2p_l1138_803c20f5a9_1
        value_6 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171(state, local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171"
    if not _by_value:
        local_t2p_l1375_ec670c2adc_0 = local_t2p_l1375_ec670c2adc_0._value if not local_t2p_l1375_ec670c2adc_0._state else local_t2p_l1375_ec670c2adc_0.get()
        local_t2p_l1376_1843ceeb01_1 = local_t2p_l1376_1843ceeb01_1._value if not local_t2p_l1376_1843ceeb01_1._state else local_t2p_l1376_1843ceeb01_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171, unit_60fbd6d9aa40, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_bae04a1171 = True
    try:
        value_3 = local_t2p_l1376_1843ceeb01_1
        value_4 = local_t2p_l1376_1843ceeb01_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_runner", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "epoch", True)
        value_8 = local_t2p_l1376_1843ceeb01_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "oldEpoch_25798", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_12, True)
        value_14 = local_t2p_l1376_1843ceeb01_1
        value_15 = local_t2p_l1375_ec670c2adc_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd(state, local_t2p_l1383_af411e62a2_0, local_t2p_l1384_fdd4fd397e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd"
    if not _by_value:
        local_t2p_l1383_af411e62a2_0 = local_t2p_l1383_af411e62a2_0._value if not local_t2p_l1383_af411e62a2_0._state else local_t2p_l1383_af411e62a2_0.get()
        local_t2p_l1384_fdd4fd397e_1 = local_t2p_l1384_fdd4fd397e_1._value if not local_t2p_l1384_fdd4fd397e_1._state else local_t2p_l1384_fdd4fd397e_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd = True
    try:
        value_3 = local_t2p_l1384_fdd4fd397e_1
        value_4 = local_t2p_l1383_af411e62a2_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_61efe19bff), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1(state, local_t2p_l1389_9c7da1fcaa_0, local_t2p_l1390_68d6b882e2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1"
    if not _by_value:
        local_t2p_l1389_9c7da1fcaa_0 = local_t2p_l1389_9c7da1fcaa_0._value if not local_t2p_l1389_9c7da1fcaa_0._state else local_t2p_l1389_9c7da1fcaa_0.get()
        local_t2p_l1390_68d6b882e2_1 = local_t2p_l1390_68d6b882e2_1._value if not local_t2p_l1390_68d6b882e2_1._state else local_t2p_l1390_68d6b882e2_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_846de09ad1 = True
    try:
        value_3 = local_t2p_l1390_68d6b882e2_1
        value_4 = local_t2p_l1390_68d6b882e2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1389_9c7da1fcaa_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97(state, local_t2p_l1485_573a8904c7_0, local_t2p_l1486_be99b795f5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97"
    if not _by_value:
        local_t2p_l1485_573a8904c7_0 = local_t2p_l1485_573a8904c7_0._value if not local_t2p_l1485_573a8904c7_0._state else local_t2p_l1485_573a8904c7_0.get()
        local_t2p_l1486_be99b795f5_1 = local_t2p_l1486_be99b795f5_1._value if not local_t2p_l1486_be99b795f5_1._state else local_t2p_l1486_be99b795f5_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97, unit_51fda80c043a, unit_5bbac5f8a3a6, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_08b1ea9a97 = True
    try:
        value_3 = local_t2p_l1486_be99b795f5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l1487_b1015d86fd_4 = value_4
        value_6 = local_t2p_l1487_b1015d86fd_4
        value_7 = "_updateState"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1488_22110936e9_9 = value_9
        value_11 = local_t2p_l1487_b1015d86fd_4
        value_12 = local_t2p_l1488_22110936e9_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1489_0387b22330_13 = value_13
        value_15 = local_t2p_l1489_0387b22330_13
        value_16 = local_t2p_l1487_b1015d86fd_4
        value_17 = local_t2p_l1488_22110936e9_9
        value_18 = local_t2p_l1485_573a8904c7_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1486_be99b795f5_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20, True)
        value_22 = _Cell(value_21)
        def value_23(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                return value_23(value_25, value_28)
            return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_2809_198d1c4826), (state, capture0, capture1,))
        value_29 = value_23(value_19, value_22)
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l1490_39ba8a5477_32 = _Cell(value_32)
        value_34 = local_t2p_l1490_39ba8a5477_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_35, True)
        value_37 = value_36
        value_38 = local_t2p_l1486_be99b795f5_1
        value_39 = local_t2p_l1485_573a8904c7_0
        value_40 = _Cell(value_39)
        def value_41(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682(state, capture0, _Cell(argument1))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                return value_41(value_43)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_66f7788682), (state, capture0,))
        value_44 = value_41(value_40)
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_44, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701(state, local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701"
    if not _by_value:
        local_t2p_l1508_b6b480bde9_0 = local_t2p_l1508_b6b480bde9_0._value if not local_t2p_l1508_b6b480bde9_0._state else local_t2p_l1508_b6b480bde9_0.get()
        local_t2p_l1509_b53483743d_1 = local_t2p_l1509_b53483743d_1._value if not local_t2p_l1509_b53483743d_1._state else local_t2p_l1509_b53483743d_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701 = True
    try:
        value_3 = local_t2p_l1509_b53483743d_1
        value_4 = local_t2p_l1508_b6b480bde9_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_265_309e27f678), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_9, 1.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6(state, local_t2p_l1602_96c3d7e989_0, local_t2p_l1603_f1dcd035a8_1, local_t2p_l1604_f70011fe1b_2, local_t2p_l1605_60750d9a57_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6"
    if not _by_value:
        local_t2p_l1602_96c3d7e989_0 = local_t2p_l1602_96c3d7e989_0._value if not local_t2p_l1602_96c3d7e989_0._state else local_t2p_l1602_96c3d7e989_0.get()
        local_t2p_l1603_f1dcd035a8_1 = local_t2p_l1603_f1dcd035a8_1._value if not local_t2p_l1603_f1dcd035a8_1._state else local_t2p_l1603_f1dcd035a8_1.get()
        local_t2p_l1604_f70011fe1b_2 = local_t2p_l1604_f70011fe1b_2._value if not local_t2p_l1604_f70011fe1b_2._state else local_t2p_l1604_f70011fe1b_2.get()
        local_t2p_l1605_60750d9a57_3 = local_t2p_l1605_60750d9a57_3._value if not local_t2p_l1605_60750d9a57_3._state else local_t2p_l1605_60750d9a57_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6, unit_51fda80c043a, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_31404bbae6 = True
    try:
        value_5 = local_t2p_l1604_f70011fe1b_2
        value_6 = local_t2p_l1605_60750d9a57_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l1606_9baef8b129_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l1606_9baef8b129_7
                value_12 = local_t2p_l1605_60750d9a57_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, "@t2:async:27540:27544:parameterInput", value_13, True)
                value_15 = local_t2p_l1606_9baef8b129_7
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_15, "info_27540", "info", True, True)
                value_17 = local_t2p_l1606_9baef8b129_7
                value_18 = local_t2p_l1602_96c3d7e989_0
                value_19 = _Cell(value_18)
                value_20 = local_t2p_l1603_f1dcd035a8_1
                value_21 = _Cell(value_20)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0._value if not capture0._state else capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1._value if not capture1._state else capture1.get()
                        value_26 = _Cell(value_25)
                        return value_22(value_24, value_26)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_275_abeec134fc), (state, capture0, capture1,))
                value_27 = value_22(value_19, value_21)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_17, value_27, True)
                raise _Return(value_28)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1607_c66fa577de_28 = _Cell(value_10.value)
                    value_30 = local_t2p_l1606_9baef8b129_7
                    value_31 = local_t2p_l1607_c66fa577de_28._value if not local_t2p_l1607_c66fa577de_28._state else local_t2p_l1607_c66fa577de_28.get()
                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_30, value_31, True)
                    value_33 = local_t2p_l1606_9baef8b129_7
                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_33, True)
                    raise _Return(value_34)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48(state, local_t2p_l1710_9db5d9f9de_0, local_t2p_l1711_eff5b67206_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48"
    if not _by_value:
        local_t2p_l1710_9db5d9f9de_0 = local_t2p_l1710_9db5d9f9de_0._value if not local_t2p_l1710_9db5d9f9de_0._state else local_t2p_l1710_9db5d9f9de_0.get()
        local_t2p_l1711_eff5b67206_1 = local_t2p_l1711_eff5b67206_1._value if not local_t2p_l1711_eff5b67206_1._state else local_t2p_l1711_eff5b67206_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48 = True
    try:
        value_3 = local_t2p_l1711_eff5b67206_1
        value_4 = local_t2p_l1711_eff5b67206_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "execution_26746", value_5, True)
        value_7 = local_t2p_l1711_eff5b67206_1
        value_8 = local_t2p_l1710_9db5d9f9de_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd(state, local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd"
    if not _by_value:
        local_t2p_l1716_01c8f5e0f8_0 = local_t2p_l1716_01c8f5e0f8_0._value if not local_t2p_l1716_01c8f5e0f8_0._state else local_t2p_l1716_01c8f5e0f8_0.get()
        local_t2p_l1717_aa343da678_1 = local_t2p_l1717_aa343da678_1._value if not local_t2p_l1717_aa343da678_1._state else local_t2p_l1717_aa343da678_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9dcd788acd = True
    try:
        value_3 = local_t2p_l1717_aa343da678_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l1718_b778939fb9_4 = value_4
        value_6 = local_t2p_l1718_b778939fb9_4
        value_7 = "resolve"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1719_f3dbdfe22f_9 = value_9
        value_11 = local_t2p_l1718_b778939fb9_4
        value_12 = local_t2p_l1719_f3dbdfe22f_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1720_a205effc23_13 = value_13
        value_15 = local_t2p_l1720_a205effc23_13
        value_16 = local_t2p_l1718_b778939fb9_4
        value_17 = local_t2p_l1719_f3dbdfe22f_9
        value_18 = _Vector([], 0)
        local_t2p_l1721_2091e83c55_18 = _Cell(value_18)
        value_20 = local_t2p_l1721_2091e83c55_18
        value_21 = value_20
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_21, True)
        value_23 = value_22
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_23, True)
        value_25 = local_t2p_l1717_aa343da678_1
        value_26 = local_t2p_l1716_01c8f5e0f8_0
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke(argument1):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9(state, capture0, _Cell(argument1))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_82a937c1d9), (state, capture0,))
        value_31 = value_28(value_27)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2(state, local_t2p_l1764_761977bbe0_0, local_t2p_l1765_66a86edfd2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2"
    if not _by_value:
        local_t2p_l1765_66a86edfd2_1 = local_t2p_l1765_66a86edfd2_1._value if not local_t2p_l1765_66a86edfd2_1._state else local_t2p_l1765_66a86edfd2_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2 = True
    try:
        value_3 = local_t2p_l1765_66a86edfd2_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7(state, local_t2p_l1766_b803a03842_0, local_t2p_l1767_da81caf929_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7"
    if not _by_value:
        local_t2p_l1766_b803a03842_0 = local_t2p_l1766_b803a03842_0._value if not local_t2p_l1766_b803a03842_0._state else local_t2p_l1766_b803a03842_0.get()
        local_t2p_l1767_da81caf929_1 = local_t2p_l1767_da81caf929_1._value if not local_t2p_l1767_da81caf929_1._state else local_t2p_l1767_da81caf929_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_460ef78ad7 = True
    try:
        value_3 = local_t2p_l1767_da81caf929_1
        value_4 = local_t2p_l1767_da81caf929_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1766_b803a03842_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_288_c0ae9ed6a2), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54(state, local_t2p_l2074_aa09c032c7_0, local_t2p_l2075_a1551d4a7a_1, local_t2p_l2076_9111a9729a_2, local_t2p_l2077_098d73c45b_3, local_t2p_l2078_8b5896a18e_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54"
    if not _by_value:
        local_t2p_l2074_aa09c032c7_0 = local_t2p_l2074_aa09c032c7_0._value if not local_t2p_l2074_aa09c032c7_0._state else local_t2p_l2074_aa09c032c7_0.get()
        local_t2p_l2075_a1551d4a7a_1 = local_t2p_l2075_a1551d4a7a_1._value if not local_t2p_l2075_a1551d4a7a_1._state else local_t2p_l2075_a1551d4a7a_1.get()
        local_t2p_l2076_9111a9729a_2 = local_t2p_l2076_9111a9729a_2._value if not local_t2p_l2076_9111a9729a_2._state else local_t2p_l2076_9111a9729a_2.get()
        local_t2p_l2078_8b5896a18e_4 = local_t2p_l2078_8b5896a18e_4._value if not local_t2p_l2078_8b5896a18e_4._state else local_t2p_l2078_8b5896a18e_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_bc3980cb54 = True
    try:
        value_6 = local_t2p_l2074_aa09c032c7_0
        value_7 = local_t2p_l2078_8b5896a18e_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_7, True)
        local_t2p_l2079_8512047026_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l2079_8512047026_8
                value_13 = local_t2p_l2074_aa09c032c7_0
                value_14 = _Cell(value_13)
                value_15 = local_t2p_l2075_a1551d4a7a_1
                value_16 = _Cell(value_15)
                value_17 = local_t2p_l2076_9111a9729a_2
                value_18 = _Cell(value_17)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1._value if not capture1._state else capture1.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture2._value if not capture2._state else capture2.get()
                        value_27 = _Cell(value_26)
                        return value_19(value_22, value_25, value_27)
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961), (state, capture0, capture1, capture2,))
                value_28 = value_19(value_14, value_16, value_18)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_12, value_28, True)
                raise _Return(value_29)
            except _Thrown as value_11:
                if value_11.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l2080_34b6c3a29c_29 = _Cell(value_11.value)
                    value_31 = local_t2p_l2079_8512047026_8
                    value_32 = local_t2p_l2080_34b6c3a29c_29._value if not local_t2p_l2080_34b6c3a29c_29._state else local_t2p_l2080_34b6c3a29c_29.get()
                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_31, value_32, True)
                    value_34 = local_t2p_l2079_8512047026_8
                    value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_34, True)
                    raise _Return(value_35)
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

_linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3 = False
def fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3"
    global _linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_kValidationEr_8630894ab3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "kValidationError", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe = False
def fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe"
    global _linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_Fiber_7216____f487cc4abe = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Fiber", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
