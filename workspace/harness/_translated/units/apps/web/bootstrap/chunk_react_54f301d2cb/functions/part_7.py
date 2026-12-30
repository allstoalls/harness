# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a(state):
    "Generated function: fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_1 = _Cell(value_1)
        value_3 = local_t2p_l9_48b1474cb7_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24(state):
    "Generated function: fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_1 = _Cell(value_1)
        value_3 = local_t2p_l11_3de17e38ad_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_3991____c3d84d7d2a = False
def fn_chunk_react_mjs_t2p_fn_3991____c3d84d7d2a(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4, local_t2p_l206_5d7f623191_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3991____c3d84d7d2a"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l206_5d7f623191_5 = local_t2p_l206_5d7f623191_5._value if not local_t2p_l206_5d7f623191_5._state else local_t2p_l206_5d7f623191_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_3991____c3d84d7d2a, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_3991____c3d84d7d2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_3991____c3d84d7d2a = True
    try:
        value_7 = "pending"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l201_6cec617665_0
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "status", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l207_f203ca8f52_13 = value_13
        value_15 = local_t2p_l207_f203ca8f52_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l201_6cec617665_0
            local_t2p_l208_22c452a454_18 = value_18
            value_20 = "status"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            local_t2p_l209_724b6680cc_21 = value_21
            value_23 = "rejected"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            local_t2p_l210_0f00f135c2_24 = value_24
            value_26 = local_t2p_l208_22c452a454_18
            value_27 = local_t2p_l209_724b6680cc_21
            value_28 = local_t2p_l210_0f00f135c2_24
            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
            value_30 = local_t2p_l210_0f00f135c2_24
            value_31 = value_30
            value_32 = value_31
            value_33 = local_t2p_l201_6cec617665_0
            local_t2p_l211_804722c2e7_33 = value_33
            value_35 = "reason"
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            local_t2p_l212_c44a312e45_36 = value_36
            value_38 = local_t2p_l206_5d7f623191_5
            local_t2p_l213_82c75efeee_38 = value_38
            value_40 = local_t2p_l211_804722c2e7_33
            value_41 = local_t2p_l212_c44a312e45_36
            value_42 = local_t2p_l213_82c75efeee_38
            value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_40, value_41, value_42, True, True)
            value_44 = local_t2p_l213_82c75efeee_38
            value_45 = value_44
            value_46 = value_45
            value_47 = value_46
            value_17 = value_47
        else:
            value_48 = local_t2p_l207_f203ca8f52_13
            value_17 = value_48
        value_49 = value_17
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8755____1bab879a79 = False
def fn_chunk_react_mjs_t2p_fn_8755____1bab879a79(state, local_t2p_l665_f03452befc_0, local_t2p_l666_e16dd55cc3_1, local_t2p_l667_78a377b956_2, local_t2p_l668_105b601752_3, local_t2p_l669_b5eb9cb06d_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8755____1bab879a79"
    if not _by_value:
        local_t2p_l665_f03452befc_0 = local_t2p_l665_f03452befc_0._value if not local_t2p_l665_f03452befc_0._state else local_t2p_l665_f03452befc_0.get()
        local_t2p_l666_e16dd55cc3_1 = local_t2p_l666_e16dd55cc3_1._value if not local_t2p_l666_e16dd55cc3_1._state else local_t2p_l666_e16dd55cc3_1.get()
        local_t2p_l669_b5eb9cb06d_4 = local_t2p_l669_b5eb9cb06d_4._value if not local_t2p_l669_b5eb9cb06d_4._state else local_t2p_l669_b5eb9cb06d_4.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_8755____1bab879a79, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_8755____1bab879a79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_8755____1bab879a79 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arguments", True, True)
        local_t2p_l670_82db0306ec_6 = value_6
        value_8 = local_t2p_l670_82db0306ec_6
        value_9 = local_t2p_l666_e16dd55cc3_1
        value_10 = _Vector([], 0)
        local_t2p_l671_de96e09137_10 = _Cell(value_10)
        value_12 = local_t2p_l671_de96e09137_10
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_9, value_13, True, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_15, True)
        value_17 = local_t2p_l665_f03452befc_0
        local_t2p_l672_cebd02ed0f_17 = value_17
        value_19 = local_t2p_l672_cebd02ed0f_17
        value_20 = "apply"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l673_c96414d41c_22 = value_22
        value_24 = local_t2p_l672_cebd02ed0f_17
        value_25 = local_t2p_l673_c96414d41c_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l674_d1ce2788bf_26 = value_26
        value_28 = local_t2p_l674_d1ce2788bf_26
        value_29 = local_t2p_l672_cebd02ed0f_17
        value_30 = local_t2p_l673_c96414d41c_22
        value_31 = local_t2p_l669_b5eb9cb06d_4
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l670_82db0306ec_6
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_33, "arguments", True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_32, value_35], 2)
        local_t2p_l675_4094721b58_36 = _Cell(value_36)
        value_38 = local_t2p_l675_4094721b58_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_42
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3 = False
def fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3(state, local_t2p_l738_fd51c84d26_0, local_t2p_l739_4aee615c49_1, local_t2p_l740_230f100a43_2, local_t2p_l741_e8080ec6eb_3, local_t2p_l742_10aee942ea_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3"
    if not _by_value:
        local_t2p_l738_fd51c84d26_0 = local_t2p_l738_fd51c84d26_0._value if not local_t2p_l738_fd51c84d26_0._state else local_t2p_l738_fd51c84d26_0.get()
        local_t2p_l739_4aee615c49_1 = local_t2p_l739_4aee615c49_1._value if not local_t2p_l739_4aee615c49_1._state else local_t2p_l739_4aee615c49_1.get()
        local_t2p_l740_230f100a43_2 = local_t2p_l740_230f100a43_2._value if not local_t2p_l740_230f100a43_2._state else local_t2p_l740_230f100a43_2.get()
        local_t2p_l741_e8080ec6eb_3 = local_t2p_l741_e8080ec6eb_3._value if not local_t2p_l741_e8080ec6eb_3._state else local_t2p_l741_e8080ec6eb_3.get()
        local_t2p_l742_10aee942ea_4 = local_t2p_l742_10aee942ea_4._value if not local_t2p_l742_10aee942ea_4._state else local_t2p_l742_10aee942ea_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3, unit_51fda80c043a, unit_b52cec155b0d
    if not _linked_fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_c as unit_b52cec155b0d
        _linked_fn_chunk_react_mjs_t2p_call_8907____d08e7c2fe3 = True
    try:
        value_6 = local_t2p_l738_fd51c84d26_0
        value_7 = local_t2p_l742_10aee942ea_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l739_4aee615c49_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l740_230f100a43_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l741_e8080ec6eb_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l742_10aee942ea_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_b52cec155b0d.fn_chunk_react_mjs_t2p_fn_8907____537b640810(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0 = False
def fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0(state, local_t2p_l756_af3588b420_0, local_t2p_l757_7ae637eae5_1, local_t2p_l758_dbb6fcd482_2, local_t2p_l759_cb36c8a1f3_3, local_t2p_l760_affd952862_4, local_t2p_l761_f1fa3d661f_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0"
    if not _by_value:
        local_t2p_l756_af3588b420_0 = local_t2p_l756_af3588b420_0._value if not local_t2p_l756_af3588b420_0._state else local_t2p_l756_af3588b420_0.get()
        local_t2p_l761_f1fa3d661f_5 = local_t2p_l761_f1fa3d661f_5._value if not local_t2p_l761_f1fa3d661f_5._state else local_t2p_l761_f1fa3d661f_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_9614____1a61a0b8c0 = True
    try:
        value_7 = local_t2p_l756_af3588b420_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "H", True)
        local_t2p_l762_958dc011ef_9 = value_9
        value_11 = local_t2p_l762_958dc011ef_9
        value_12 = "useMemoCache"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l763_8a8c0ae1d2_14 = value_14
        value_16 = local_t2p_l762_958dc011ef_9
        value_17 = local_t2p_l763_8a8c0ae1d2_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l764_cc48d4c60a_18 = value_18
        value_20 = local_t2p_l764_cc48d4c60a_18
        value_21 = local_t2p_l762_958dc011ef_9
        value_22 = local_t2p_l763_8a8c0ae1d2_14
        value_23 = local_t2p_l761_f1fa3d661f_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l765_375e29e749_25 = _Cell(value_25)
        value_27 = local_t2p_l765_375e29e749_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_11685____81fc10b719 = False
def fn_chunk_react_mjs_t2p_call_11685____81fc10b719(state, local_t2p_l950_7de07bd2bf_0, local_t2p_l951_11288e5c97_1, local_t2p_l952_472874aa9d_2, local_t2p_l953_200146000a_3, local_t2p_l954_f29885f9c6_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_11685____81fc10b719"
    if not _by_value:
        local_t2p_l950_7de07bd2bf_0 = local_t2p_l950_7de07bd2bf_0._value if not local_t2p_l950_7de07bd2bf_0._state else local_t2p_l950_7de07bd2bf_0.get()
        local_t2p_l951_11288e5c97_1 = local_t2p_l951_11288e5c97_1._value if not local_t2p_l951_11288e5c97_1._state else local_t2p_l951_11288e5c97_1.get()
        local_t2p_l952_472874aa9d_2 = local_t2p_l952_472874aa9d_2._value if not local_t2p_l952_472874aa9d_2._state else local_t2p_l952_472874aa9d_2.get()
        local_t2p_l953_200146000a_3 = local_t2p_l953_200146000a_3._value if not local_t2p_l953_200146000a_3._state else local_t2p_l953_200146000a_3.get()
        local_t2p_l954_f29885f9c6_4 = local_t2p_l954_f29885f9c6_4._value if not local_t2p_l954_f29885f9c6_4._state else local_t2p_l954_f29885f9c6_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_11685____81fc10b719, unit_448534836553, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_11685____81fc10b719:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_11685____81fc10b719 = True
    try:
        value_6 = local_t2p_l950_7de07bd2bf_0
        value_7 = local_t2p_l954_f29885f9c6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l951_11288e5c97_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l952_472874aa9d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l953_200146000a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l954_f29885f9c6_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_11685____2f8fc6b961(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a = False
def fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a(state, local_t2p_l1157_6c11c070c5_0, local_t2p_l1158_8d21511e14_1, local_t2p_l1159_12f04476ea_2, local_t2p_l1160_6c8c034605_3, local_t2p_l1161_eed74e8b28_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a"
    if not _by_value:
        local_t2p_l1157_6c11c070c5_0 = local_t2p_l1157_6c11c070c5_0._value if not local_t2p_l1157_6c11c070c5_0._state else local_t2p_l1157_6c11c070c5_0.get()
        local_t2p_l1158_8d21511e14_1 = local_t2p_l1158_8d21511e14_1._value if not local_t2p_l1158_8d21511e14_1._state else local_t2p_l1158_8d21511e14_1.get()
        local_t2p_l1159_12f04476ea_2 = local_t2p_l1159_12f04476ea_2._value if not local_t2p_l1159_12f04476ea_2._state else local_t2p_l1159_12f04476ea_2.get()
        local_t2p_l1160_6c8c034605_3 = local_t2p_l1160_6c8c034605_3._value if not local_t2p_l1160_6c8c034605_3._state else local_t2p_l1160_6c8c034605_3.get()
        local_t2p_l1161_eed74e8b28_4 = local_t2p_l1161_eed74e8b28_4._value if not local_t2p_l1161_eed74e8b28_4._state else local_t2p_l1161_eed74e8b28_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a, unit_448534836553, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_13117____cfaedeeb1a = True
    try:
        value_6 = local_t2p_l1157_6c11c070c5_0
        value_7 = local_t2p_l1161_eed74e8b28_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1158_8d21511e14_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1159_12f04476ea_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1160_6c8c034605_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1161_eed74e8b28_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1161_eed74e8b28_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_13117____a174f4e9c1(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_13651____92102c5219 = False
def fn_chunk_react_mjs_t2p_fn_13651____92102c5219(state, local_t2p_l1227_ef2c531b43_0, local_t2p_l1228_8a8582b8d4_1, local_t2p_l1229_d26f282504_2, local_t2p_l1230_61b738fa33_3, local_t2p_l1231_ab187d4a51_4, local_t2p_l1232_a20fc405fc_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13651____92102c5219"
    if not _by_value:
        local_t2p_l1227_ef2c531b43_0 = local_t2p_l1227_ef2c531b43_0._value if not local_t2p_l1227_ef2c531b43_0._state else local_t2p_l1227_ef2c531b43_0.get()
        local_t2p_l1232_a20fc405fc_5 = local_t2p_l1232_a20fc405fc_5._value if not local_t2p_l1232_a20fc405fc_5._state else local_t2p_l1232_a20fc405fc_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_13651____92102c5219, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_13651____92102c5219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_13651____92102c5219 = True
    try:
        value_7 = local_t2p_l1227_ef2c531b43_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "H", True)
        local_t2p_l1233_02930c609c_9 = value_9
        value_11 = local_t2p_l1233_02930c609c_9
        value_12 = "useRef"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1234_31d2410eb2_14 = value_14
        value_16 = local_t2p_l1233_02930c609c_9
        value_17 = local_t2p_l1234_31d2410eb2_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1235_32a929953e_18 = value_18
        value_20 = local_t2p_l1235_32a929953e_18
        value_21 = local_t2p_l1233_02930c609c_9
        value_22 = local_t2p_l1234_31d2410eb2_14
        value_23 = local_t2p_l1232_a20fc405fc_5
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l1236_b2972e2f1a_25 = _Cell(value_25)
        value_27 = local_t2p_l1236_b2972e2f1a_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs__initialization_cell_____036509b180 = False
def fn_chunk_react_mjs__initialization_cell_____036509b180(state) -> None:
    "Generated function: fn_chunk_react_mjs__initialization_cell_____036509b180"
    global _linked_fn_chunk_react_mjs__initialization_cell_____036509b180, unit_18aded78191e
    if not _linked_fn_chunk_react_mjs__initialization_cell_____036509b180:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_1 as unit_18aded78191e
        _linked_fn_chunk_react_mjs__initialization_cell_____036509b180 = True
    try:
        value_1 = unit_18aded78191e.fn_chunk_react_mjs__initialization_____669d886ae3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
