# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6 = False
def fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2, local_t2p_l94_457d2acd90_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6"
    global _linked_fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_2819____5c04d985a6 = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_chunk_react_mjs_t2p_fn_3191____42a5263e66 = False
def fn_chunk_react_mjs_t2p_fn_3191____42a5263e66(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4, local_t2p_l132_5f21fb8a24_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3191____42a5263e66"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
        local_t2p_l132_5f21fb8a24_5 = local_t2p_l132_5f21fb8a24_5._value if not local_t2p_l132_5f21fb8a24_5._state else local_t2p_l132_5f21fb8a24_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_3191____42a5263e66, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_mjs_t2p_fn_3191____42a5263e66:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_mjs_t2p_fn_3191____42a5263e66 = True
    try:
        value_7 = "object"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l132_5f21fb8a24_5
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l133_93c8fd8dd5_15 = _Cell(value_15)
        while True:
            value_17 = True
            if not value_17:
                break
            try:
                value_18 = local_t2p_l133_93c8fd8dd5_15._value if not local_t2p_l133_93c8fd8dd5_15._state else local_t2p_l133_93c8fd8dd5_15.get()
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
                if value_19:
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_21 = local_t2p_l132_5f21fb8a24_5
                    value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_21, True)
                    value_23 = not (value_22)
                    value_24 = value_23
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                    local_t2p_l133_93c8fd8dd5_15._value = value_25
                    local_t2p_l133_93c8fd8dd5_15._state = 0
                else:
                    raise _Break()
                value_26 = local_t2p_l133_93c8fd8dd5_15._value if not local_t2p_l133_93c8fd8dd5_15._state else local_t2p_l133_93c8fd8dd5_15.get()
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                if value_27:
                    value_28 = local_t2p_l132_5f21fb8a24_5
                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "$$typeof", True)
                    value_30 = local_t2p_l127_ca7e0756c7_0
                    value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
                    value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_31, True)
                    value_33 = value_32
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                    local_t2p_l133_93c8fd8dd5_15._value = value_34
                    local_t2p_l133_93c8fd8dd5_15._state = 0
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
        value_35 = local_t2p_l133_93c8fd8dd5_15._value if not local_t2p_l133_93c8fd8dd5_15._state else local_t2p_l133_93c8fd8dd5_15.get()
        value_36 = value_35
        return value_36
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_3191____e36677ff14 = False
def fn_chunk_react_mjs_t2p_call_3191____e36677ff14(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, local_t2p_l138_ca7e7b6362_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_3191____e36677ff14"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
        local_t2p_l136_ae846fa7aa_2 = local_t2p_l136_ae846fa7aa_2._value if not local_t2p_l136_ae846fa7aa_2._state else local_t2p_l136_ae846fa7aa_2.get()
        local_t2p_l137_81d478ef98_3 = local_t2p_l137_81d478ef98_3._value if not local_t2p_l137_81d478ef98_3._state else local_t2p_l137_81d478ef98_3.get()
        local_t2p_l138_ca7e7b6362_4 = local_t2p_l138_ca7e7b6362_4._value if not local_t2p_l138_ca7e7b6362_4._state else local_t2p_l138_ca7e7b6362_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_3191____e36677ff14, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_3191____e36677ff14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_3191____e36677ff14 = True
    try:
        value_6 = local_t2p_l134_a802cd0be7_0
        value_7 = local_t2p_l138_ca7e7b6362_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l135_096085a258_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l136_ae846fa7aa_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l137_81d478ef98_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l138_ca7e7b6362_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_chunk_react_mjs_t2p_fn_3191____42a5263e66(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_3480____da9501ca76 = False
def fn_chunk_react_mjs_t2p_fn_3480____da9501ca76(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3, local_t2p_l169_cfb1510321_4, local_t2p_l170_ee05324780_5, local_t2p_l171_a234491217_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3480____da9501ca76"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l170_ee05324780_5 = local_t2p_l170_ee05324780_5._value if not local_t2p_l170_ee05324780_5._state else local_t2p_l170_ee05324780_5.get()
        local_t2p_l171_a234491217_6 = local_t2p_l171_a234491217_6._value if not local_t2p_l171_a234491217_6._state else local_t2p_l171_a234491217_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_3480____da9501ca76, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_mjs_t2p_fn_3480____da9501ca76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_mjs_t2p_fn_3480____da9501ca76 = True
    try:
        value_8 = "object"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = local_t2p_l170_ee05324780_5
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        local_t2p_l172_329f1406cf_16 = _Cell(value_16)
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                value_19 = local_t2p_l172_329f1406cf_16._value if not local_t2p_l172_329f1406cf_16._state else local_t2p_l172_329f1406cf_16.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                if value_20:
                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_22 = local_t2p_l170_ee05324780_5
                    value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_21, value_22, True)
                    value_24 = not (value_23)
                    value_25 = value_24
                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                    local_t2p_l172_329f1406cf_16._value = value_26
                    local_t2p_l172_329f1406cf_16._state = 0
                else:
                    raise _Break()
                value_27 = local_t2p_l172_329f1406cf_16._value if not local_t2p_l172_329f1406cf_16._state else local_t2p_l172_329f1406cf_16.get()
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
                if value_28:
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_30 = _Cell(value_29)
                    value_31 = local_t2p_l170_ee05324780_5
                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "key", True)
                    value_33 = _Cell(value_32)
                    value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_30, value_33)
                    value_35 = not (value_34)
                    value_36 = value_35
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                    local_t2p_l172_329f1406cf_16._value = value_37
                    local_t2p_l172_329f1406cf_16._state = 0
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
        value_38 = local_t2p_l172_329f1406cf_16._value if not local_t2p_l172_329f1406cf_16._state else local_t2p_l172_329f1406cf_16.get()
        value_39 = value_38
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_42 = local_t2p_l165_e9f40e69ab_0
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_45 = ""
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
            value_47 = local_t2p_l170_ee05324780_5
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "key", True)
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_48, True)
            value_50 = _Cell(value_49)
            value_51 = _Vector([value_50], 1)
            local_t2p_l173_06567c6827_51 = _Cell(value_51)
            value_53 = local_t2p_l173_06567c6827_51
            value_54 = value_53
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_54, "escape", True, True)
            value_41 = value_55
        else:
            value_56 = local_t2p_l171_a234491217_6
            local_t2p_l174_40543aba3e_56 = value_56
            value_58 = local_t2p_l174_40543aba3e_56
            value_59 = "toString"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
            local_t2p_l175_9a4619eb6b_61 = value_61
            value_63 = local_t2p_l174_40543aba3e_56
            value_64 = local_t2p_l175_9a4619eb6b_61
            value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
            local_t2p_l176_e12fe5541c_65 = value_65
            value_67 = local_t2p_l176_e12fe5541c_65
            value_68 = local_t2p_l174_40543aba3e_56
            value_69 = local_t2p_l175_9a4619eb6b_61
            value_70 = 36.0
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
            value_72 = _Cell(value_71)
            value_73 = _Vector([value_72], 1)
            local_t2p_l177_6943ff4e80_73 = _Cell(value_73)
            value_75 = local_t2p_l177_6943ff4e80_73
            value_76 = value_75
            value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_76, True)
            value_78 = value_77
            value_41 = value_78
        return value_41
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_6514____eb2bf70fae = False
def fn_chunk_react_mjs_t2p_fn_6514____eb2bf70fae(state, local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, local_t2p_l476_ffeb3cef7b_2, local_t2p_l477_c38470c0d3_3, local_t2p_l478_ae37251f97_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_6514____eb2bf70fae"
    if not _by_value:
        local_t2p_l478_ae37251f97_4 = local_t2p_l478_ae37251f97_4._value if not local_t2p_l478_ae37251f97_4._state else local_t2p_l478_ae37251f97_4.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_6514____eb2bf70fae, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_83e8e62558a4, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_c6ab4ad0ba78, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_6514____eb2bf70fae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_4 as unit_83e8e62558a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_6514____eb2bf70fae = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctor", True, True)
        local_t2p_l479_05409d6a8c_6 = value_6
        value_8 = local_t2p_l479_05409d6a8c_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "thenable", True, True)
        local_t2p_l480_3616a0eccc_11 = value_11
        value_13 = local_t2p_l480_3616a0eccc_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = 1.0
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_17, True)
        value_19 = local_t2p_l478_ae37251f97_4
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "_status", True)
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = local_t2p_l479_05409d6a8c_6
            value_26 = local_t2p_l478_ae37251f97_4
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "_result", True)
            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_25, value_27, True)
            value_29 = local_t2p_l480_3616a0eccc_11
            value_30 = local_t2p_l479_05409d6a8c_6
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_33 = _Vector([], 0)
            local_t2p_l481_b96326ab50_33 = _Cell(value_33)
            value_35 = local_t2p_l481_b96326ab50_33
            value_36 = value_35
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_36, "ctor", True, True)
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_29, value_37, True)
            value_39 = local_t2p_l480_3616a0eccc_11
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            local_t2p_l482_951451dd01_40 = value_40
            value_42 = local_t2p_l482_951451dd01_40
            value_43 = "then"
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
            local_t2p_l483_22f2ebc3d5_45 = value_45
            value_47 = local_t2p_l482_951451dd01_40
            value_48 = local_t2p_l483_22f2ebc3d5_45
            value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
            local_t2p_l484_6f79ce13b2_49 = value_49
            value_51 = local_t2p_l484_6f79ce13b2_49
            value_52 = local_t2p_l482_951451dd01_40
            value_53 = local_t2p_l483_22f2ebc3d5_45
            value_54 = local_t2p_l478_ae37251f97_4
            value_55 = _Cell(value_54)
            value_56 = local_t2p_l480_3616a0eccc_11
            value_57 = _Cell(value_56)
            def value_58(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_6628____29e7a85616(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_59 = capture0._value if not capture0._state else capture0.get()
                    value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                    value_61 = _Cell(value_60)
                    value_62 = capture1._value if not capture1._state else capture1.get()
                    value_63 = _Cell(value_62)
                    return value_58(value_61, value_63)
                return _Function(unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_6628____29e7a85616, invoke, clone, state._function_code(unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_6628____29e7a85616), (state, capture0, capture1,))
            value_64 = value_58(value_55, value_57)
            value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(moduleObject){if(0===payload._status||-1===payload._status)payload._status=1,payload._result=moduleObject,void 0===thenable.status&&(thenable.status=`fulfilled`,thenable.value=moduleObject)}", True, True, value_64, True)
            value_66 = _Cell(value_65)
            value_67 = local_t2p_l478_ae37251f97_4
            value_68 = _Cell(value_67)
            value_69 = local_t2p_l480_3616a0eccc_11
            value_70 = _Cell(value_69)
            def value_71(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_72 = capture0._value if not capture0._state else capture0.get()
                    value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                    value_74 = _Cell(value_73)
                    value_75 = capture1._value if not capture1._state else capture1.get()
                    value_76 = _Cell(value_75)
                    return value_71(value_74, value_76)
                return _Function(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e, invoke, clone, state._function_code(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e), (state, capture0, capture1,))
            value_77 = value_71(value_68, value_70)
            value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function(error){if(0===payload._status||-1===payload._status)payload._status=2,payload._result=error,void 0===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)}", True, True, value_77, True)
            value_79 = _Cell(value_78)
            value_80 = _Vector([value_66, value_79], 2)
            local_t2p_l485_5c45851d91_80 = _Cell(value_80)
            value_82 = local_t2p_l485_5c45851d91_80
            value_83 = value_82
            value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_83, True)
            value_85 = value_84
            value_86 = 1.0
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
            value_88 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_87, True)
            value_89 = local_t2p_l478_ae37251f97_4
            value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "_status", True)
            value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_88, value_90, True)
            value_92 = value_91
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
            local_t2p_l486_cac44bebe9_93 = value_93
            value_95 = local_t2p_l486_cac44bebe9_93
            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
            if value_96:
                def value_98():
                    nonlocal local_t2p_l478_ae37251f97_4
                    value_99 = local_t2p_l478_ae37251f97_4
                    local_t2p_l487_b0a398fc1c_99 = value_99
                    value_101 = "_status"
                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                    local_t2p_l488_78b76163f2_102 = value_102
                    value_104 = 0.0
                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_104,))
                    local_t2p_l489_42336b02b8_105 = value_105
                    value_107 = local_t2p_l487_b0a398fc1c_99
                    value_108 = local_t2p_l488_78b76163f2_102
                    value_109 = local_t2p_l489_42336b02b8_105
                    value_110 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_107, value_108, value_109, True, True)
                    value_111 = local_t2p_l489_42336b02b8_105
                    value_112 = value_111
                    value_113 = value_112
                    return value_113
                value_114 = value_98()
                value_115 = local_t2p_l478_ae37251f97_4
                local_t2p_l490_58e23165ad_115 = value_115
                value_117 = "_result"
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                local_t2p_l491_126243e8fb_118 = value_118
                def value_120():
                    nonlocal local_t2p_l478_ae37251f97_4
                    value_121 = local_t2p_l480_3616a0eccc_11
                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
                    local_t2p_l492_e3178678e3_122 = value_122
                    value_124 = local_t2p_l490_58e23165ad_115
                    value_125 = local_t2p_l491_126243e8fb_118
                    value_126 = local_t2p_l492_e3178678e3_122
                    value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_124, value_125, value_126, True, True)
                    value_128 = local_t2p_l492_e3178678e3_122
                    value_129 = value_128
                    return value_129
                value_130 = value_120()
                value_131 = value_130
                value_132 = value_131
                value_97 = value_132
            else:
                value_133 = local_t2p_l486_cac44bebe9_93
                value_97 = value_133
            value_134 = value_97
        else:
            pass
        value_135 = 1.0
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
        value_137 = local_t2p_l478_ae37251f97_4
        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "_status", True)
        value_139 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_136, value_138, True)
        value_140 = value_139
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_140,))
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_141, True)
        if value_142:
            value_143 = local_t2p_l478_ae37251f97_4
            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_143, "_result", True)
            value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "default", True)
            raise _Return(value_145)
        else:
            pass
        value_146 = local_t2p_l478_ae37251f97_4
        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_146, "_result", True)
        raise _Thrown("_exception_e18b50ad06c684", value_147, True)
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_148)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_1565____153dc69509 = False
def fn_chunk_react_mjs_t2p_fn_1565____153dc69509(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, local_t2p_l577_ad277bd12b_2, local_t2p_l578_3cf192e1e4_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_1565____153dc69509"
    global _linked_fn_chunk_react_mjs_t2p_fn_1565____153dc69509, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_1565____153dc69509:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_1565____153dc69509 = True
    try:
        value_5 = 1.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        return value_10
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_mjs_t2p_call_1565____1184528593(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, local_t2p_l582_9d7e92cd4c_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_1565____1184528593"
    if not _by_value:
        local_t2p_l579_5663c96628_0 = local_t2p_l579_5663c96628_0._value if not local_t2p_l579_5663c96628_0._state else local_t2p_l579_5663c96628_0.get()
        local_t2p_l580_2e3b90f1e5_1 = local_t2p_l580_2e3b90f1e5_1._value if not local_t2p_l580_2e3b90f1e5_1._state else local_t2p_l580_2e3b90f1e5_1.get()
        local_t2p_l581_a21ccbd132_2 = local_t2p_l581_a21ccbd132_2._value if not local_t2p_l581_a21ccbd132_2._state else local_t2p_l581_a21ccbd132_2.get()
        local_t2p_l582_9d7e92cd4c_3 = local_t2p_l582_9d7e92cd4c_3._value if not local_t2p_l582_9d7e92cd4c_3._state else local_t2p_l582_9d7e92cd4c_3.get()
    try:
        value_5 = local_t2p_l582_9d7e92cd4c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l579_5663c96628_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l580_2e3b90f1e5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l581_a21ccbd132_2
        value_12 = _Cell(value_11)
        value_13 = fn_chunk_react_mjs_t2p_fn_1565____153dc69509(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_9614____4327fa7707 = False
def fn_chunk_react_mjs_t2p_call_9614____4327fa7707(state, local_t2p_l766_b9767ceb6a_0, local_t2p_l767_4e0b331f2b_1, local_t2p_l768_78a200b398_2, local_t2p_l769_9461ad846f_3, local_t2p_l770_844ab64cac_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_9614____4327fa7707"
    if not _by_value:
        local_t2p_l766_b9767ceb6a_0 = local_t2p_l766_b9767ceb6a_0._value if not local_t2p_l766_b9767ceb6a_0._state else local_t2p_l766_b9767ceb6a_0.get()
        local_t2p_l767_4e0b331f2b_1 = local_t2p_l767_4e0b331f2b_1._value if not local_t2p_l767_4e0b331f2b_1._state else local_t2p_l767_4e0b331f2b_1.get()
        local_t2p_l768_78a200b398_2 = local_t2p_l768_78a200b398_2._value if not local_t2p_l768_78a200b398_2._state else local_t2p_l768_78a200b398_2.get()
        local_t2p_l769_9461ad846f_3 = local_t2p_l769_9461ad846f_3._value if not local_t2p_l769_9461ad846f_3._state else local_t2p_l769_9461ad846f_3.get()
        local_t2p_l770_844ab64cac_4 = local_t2p_l770_844ab64cac_4._value if not local_t2p_l770_844ab64cac_4._state else local_t2p_l770_844ab64cac_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_9614____4327fa7707, unit_51fda80c043a, unit_f7fbc2355203
    if not _linked_fn_chunk_react_mjs_t2p_call_9614____4327fa7707:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        _linked_fn_chunk_react_mjs_t2p_call_9614____4327fa7707 = True
    try:
        value_6 = local_t2p_l766_b9767ceb6a_0
        value_7 = local_t2p_l770_844ab64cac_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l767_4e0b331f2b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l768_78a200b398_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l769_9461ad846f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l770_844ab64cac_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_f7fbc2355203.fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e = False
def fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e(state, local_t2p_l771_ef86241590_0, local_t2p_l772_01e028b4d2_1, local_t2p_l773_25a2d54c13_2, local_t2p_l774_f1bfee5ad1_3, local_t2p_l775_706758f197_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e"
    if not _by_value:
        local_t2p_l771_ef86241590_0 = local_t2p_l771_ef86241590_0._value if not local_t2p_l771_ef86241590_0._state else local_t2p_l771_ef86241590_0.get()
        local_t2p_l772_01e028b4d2_1 = local_t2p_l772_01e028b4d2_1._value if not local_t2p_l772_01e028b4d2_1._state else local_t2p_l772_01e028b4d2_1.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_9758____403b3ea62e = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arguments", True, True)
        local_t2p_l776_8a3d472d54_6 = value_6
        value_8 = local_t2p_l776_8a3d472d54_6
        value_9 = local_t2p_l772_01e028b4d2_1
        value_10 = _Vector([], 0)
        local_t2p_l777_73013fae5a_10 = _Cell(value_10)
        value_12 = local_t2p_l777_73013fae5a_10
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_9, value_13, True, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_15, True)
        value_17 = local_t2p_l771_ef86241590_0
        local_t2p_l778_53aa33fb10_17 = value_17
        value_19 = local_t2p_l778_53aa33fb10_17
        value_20 = "apply"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l779_c8c1da2317_22 = value_22
        value_24 = local_t2p_l778_53aa33fb10_17
        value_25 = local_t2p_l779_c8c1da2317_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l780_fbfd6948bc_26 = value_26
        value_28 = local_t2p_l780_fbfd6948bc_26
        value_29 = local_t2p_l778_53aa33fb10_17
        value_30 = local_t2p_l779_c8c1da2317_22
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l776_8a3d472d54_6
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_33, "arguments", True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_32, value_35], 2)
        local_t2p_l781_c47e86511d_36 = _Cell(value_36)
        value_38 = local_t2p_l781_c47e86511d_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_39, True)
        value_41 = value_40
        return value_41
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_14014____0d694c219e = False
def fn_chunk_react_mjs_t2p_fn_14014____0d694c219e(state, local_t2p_l1274_8901729a71_0, local_t2p_l1275_9115866005_1, local_t2p_l1276_43936b19d9_2, local_t2p_l1277_94638e1996_3, local_t2p_l1278_68996767a6_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_14014____0d694c219e"
    if not _by_value:
        local_t2p_l1274_8901729a71_0 = local_t2p_l1274_8901729a71_0._value if not local_t2p_l1274_8901729a71_0._state else local_t2p_l1274_8901729a71_0.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_14014____0d694c219e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_14014____0d694c219e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_14014____0d694c219e = True
    try:
        value_6 = local_t2p_l1274_8901729a71_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "H", True)
        local_t2p_l1279_3218deda96_8 = value_8
        value_10 = local_t2p_l1279_3218deda96_8
        value_11 = "useTransition"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l1280_d765974cf1_13 = value_13
        value_15 = local_t2p_l1279_3218deda96_8
        value_16 = local_t2p_l1280_d765974cf1_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l1281_1d37910f04_17 = value_17
        value_19 = local_t2p_l1281_1d37910f04_17
        value_20 = local_t2p_l1279_3218deda96_8
        value_21 = local_t2p_l1280_d765974cf1_13
        value_22 = _Vector([], 0)
        local_t2p_l1282_a3c76ab328_22 = _Cell(value_22)
        value_24 = local_t2p_l1282_a3c76ab328_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_25, True)
        value_27 = value_26
        return value_27
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_module_reference_chu_a397ed6477 = False
def fn_chunk_react_mjs_t2p_module_reference_chu_a397ed6477(state):
    "Generated function: fn_chunk_react_mjs_t2p_module_reference_chu_a397ed6477"
    global _linked_fn_chunk_react_mjs_t2p_module_reference_chu_a397ed6477, unit_2224c8218ad9
    if not _linked_fn_chunk_react_mjs_t2p_module_reference_chu_a397ed6477:
        from harness._translated.units.apps.web.bootstrap import chunk_react_54f301d2cb as unit_2224c8218ad9
        _linked_fn_chunk_react_mjs_t2p_module_reference_chu_a397ed6477 = True
    _leaf_result = None
    value_1 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
