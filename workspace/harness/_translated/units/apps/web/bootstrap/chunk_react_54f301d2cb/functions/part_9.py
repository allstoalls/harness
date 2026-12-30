# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_mjs_t2p_top_14359____cb1997ddea(state) -> None:
    "Generated function: fn_chunk_react_mjs_t2p_top_14359____cb1997ddea"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_3083____536c310b54 = False
def fn_chunk_react_mjs_t2p_fn_3083____536c310b54(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3, local_t2p_l118_0f6ac37989_4, local_t2p_l119_ee62bc8e3f_5, local_t2p_l120_83e9545801_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3083____536c310b54"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
        local_t2p_l119_ee62bc8e3f_5 = local_t2p_l119_ee62bc8e3f_5._value if not local_t2p_l119_ee62bc8e3f_5._state else local_t2p_l119_ee62bc8e3f_5.get()
        local_t2p_l120_83e9545801_6 = local_t2p_l120_83e9545801_6._value if not local_t2p_l120_83e9545801_6._state else local_t2p_l120_83e9545801_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_3083____536c310b54, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_3083____536c310b54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_3083____536c310b54 = True
    try:
        value_8 = local_t2p_l114_c1b047f1d0_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l119_ee62bc8e3f_5
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "type", True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l120_83e9545801_6
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l119_ee62bc8e3f_5
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "props", True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_13, value_15, value_18], 3)
        local_t2p_l121_e79894b9e9_19 = _Cell(value_19)
        value_21 = local_t2p_l121_e79894b9e9_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_22, "ReactElement", True, True)
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e = False
def fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e(state, local_t2p_l468_2160f67ed6_0, local_t2p_l469_aa49a37ac2_1, local_t2p_l470_0dc2b312c2_2, local_t2p_l471_c83676c4ec_3, local_t2p_l472_0e053d156a_4, local_t2p_l473_c953517ffb_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e"
    if not _by_value:
        local_t2p_l468_2160f67ed6_0 = local_t2p_l468_2160f67ed6_0._value if not local_t2p_l468_2160f67ed6_0._state else local_t2p_l468_2160f67ed6_0.get()
        local_t2p_l469_aa49a37ac2_1 = local_t2p_l469_aa49a37ac2_1._value if not local_t2p_l469_aa49a37ac2_1._state else local_t2p_l469_aa49a37ac2_1.get()
        local_t2p_l470_0dc2b312c2_2 = local_t2p_l470_0dc2b312c2_2._value if not local_t2p_l470_0dc2b312c2_2._state else local_t2p_l470_0dc2b312c2_2.get()
        local_t2p_l471_c83676c4ec_3 = local_t2p_l471_c83676c4ec_3._value if not local_t2p_l471_c83676c4ec_3._state else local_t2p_l471_c83676c4ec_3.get()
        local_t2p_l472_0e053d156a_4 = local_t2p_l472_0e053d156a_4._value if not local_t2p_l472_0e053d156a_4._state else local_t2p_l472_0e053d156a_4.get()
        local_t2p_l473_c953517ffb_5 = local_t2p_l473_c953517ffb_5._value if not local_t2p_l473_c953517ffb_5._state else local_t2p_l473_c953517ffb_5.get()
    global _linked_fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e, unit_51fda80c043a, unit_89aeb181ab20
    if not _linked_fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_b as unit_89aeb181ab20
        _linked_fn_chunk_react_mjs_t2p_call_6828____c9fa6e1c4e = True
    try:
        value_7 = local_t2p_l468_2160f67ed6_0
        value_8 = local_t2p_l469_aa49a37ac2_1
        value_9 = local_t2p_l473_c953517ffb_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l470_0dc2b312c2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l471_c83676c4ec_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l472_0e053d156a_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l473_c953517ffb_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_89aeb181ab20.fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_7667____bf70ecb989 = False
def fn_chunk_react_mjs_t2p_call_7667____bf70ecb989(state, local_t2p_l533_ecda6dd5e5_0, local_t2p_l534_4bfc2a95c8_1, local_t2p_l535_ce7ac7303c_2, local_t2p_l536_9efe786c56_3, local_t2p_l537_b6bbef3564_4, local_t2p_l538_5b7157ca52_5, local_t2p_l539_8d81df9e6d_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_7667____bf70ecb989"
    if not _by_value:
        local_t2p_l533_ecda6dd5e5_0 = local_t2p_l533_ecda6dd5e5_0._value if not local_t2p_l533_ecda6dd5e5_0._state else local_t2p_l533_ecda6dd5e5_0.get()
        local_t2p_l534_4bfc2a95c8_1 = local_t2p_l534_4bfc2a95c8_1._value if not local_t2p_l534_4bfc2a95c8_1._state else local_t2p_l534_4bfc2a95c8_1.get()
        local_t2p_l535_ce7ac7303c_2 = local_t2p_l535_ce7ac7303c_2._value if not local_t2p_l535_ce7ac7303c_2._state else local_t2p_l535_ce7ac7303c_2.get()
        local_t2p_l536_9efe786c56_3 = local_t2p_l536_9efe786c56_3._value if not local_t2p_l536_9efe786c56_3._state else local_t2p_l536_9efe786c56_3.get()
        local_t2p_l537_b6bbef3564_4 = local_t2p_l537_b6bbef3564_4._value if not local_t2p_l537_b6bbef3564_4._state else local_t2p_l537_b6bbef3564_4.get()
        local_t2p_l538_5b7157ca52_5 = local_t2p_l538_5b7157ca52_5._value if not local_t2p_l538_5b7157ca52_5._state else local_t2p_l538_5b7157ca52_5.get()
        local_t2p_l539_8d81df9e6d_6 = local_t2p_l539_8d81df9e6d_6._value if not local_t2p_l539_8d81df9e6d_6._state else local_t2p_l539_8d81df9e6d_6.get()
    global _linked_fn_chunk_react_mjs_t2p_call_7667____bf70ecb989, unit_51fda80c043a, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_7667____bf70ecb989:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_7667____bf70ecb989 = True
    try:
        value_8 = local_t2p_l533_ecda6dd5e5_0
        value_9 = local_t2p_l534_4bfc2a95c8_1
        value_10 = local_t2p_l535_ce7ac7303c_2
        value_11 = local_t2p_l539_8d81df9e6d_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l536_9efe786c56_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l537_b6bbef3564_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l538_5b7157ca52_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l539_8d81df9e6d_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_7667____71654b53a7(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_1667____412338af5d = False
def fn_chunk_react_mjs_t2p_fn_1667____412338af5d(state, local_t2p_l599_5709d435a3_0, local_t2p_l600_fe6a3b0fe8_1, local_t2p_l601_17bd24895f_2, local_t2p_l602_35ad8f350d_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_1667____412338af5d"
    global _linked_fn_chunk_react_mjs_t2p_fn_1667____412338af5d, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_1667____412338af5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_1667____412338af5d = True
    _leaf_result = None
    value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn_chunk_react_mjs_t2p_fn_1931____9e44329e42 = False
def fn_chunk_react_mjs_t2p_fn_1931____9e44329e42(state, local_t2p_l607_d1388aeabe_0, local_t2p_l608_0813a5c274_1, local_t2p_l609_8eb6f84026_2, local_t2p_l610_8fcb7e5587_3, local_t2p_l611_023b6f0a0f_4, local_t2p_l612_762577214f_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_1931____9e44329e42"
    if not _by_value:
        local_t2p_l610_8fcb7e5587_3 = local_t2p_l610_8fcb7e5587_3._value if not local_t2p_l610_8fcb7e5587_3._state else local_t2p_l610_8fcb7e5587_3.get()
        local_t2p_l611_023b6f0a0f_4 = local_t2p_l611_023b6f0a0f_4._value if not local_t2p_l611_023b6f0a0f_4._state else local_t2p_l611_023b6f0a0f_4.get()
        local_t2p_l612_762577214f_5 = local_t2p_l612_762577214f_5._value if not local_t2p_l612_762577214f_5._state else local_t2p_l612_762577214f_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_1931____9e44329e42, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_mjs_t2p_fn_1931____9e44329e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_mjs_t2p_fn_1931____9e44329e42 = True
    try:
        value_7 = "object"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l611_023b6f0a0f_4
        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        local_t2p_l613_d8b1291d46_16 = _Cell(value_16)
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                value_19 = local_t2p_l613_d8b1291d46_16._value if not local_t2p_l613_d8b1291d46_16._state else local_t2p_l613_d8b1291d46_16.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                if value_20:
                    def value_21():
                        nonlocal local_t2p_l610_8fcb7e5587_3, local_t2p_l611_023b6f0a0f_4, local_t2p_l612_762577214f_5
                        value_22 = "function"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        value_24 = local_t2p_l611_023b6f0a0f_4
                        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_24, True)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_27, True)
                        value_29 = not (value_28)
                        value_30 = value_29
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                        local_t2p_l613_d8b1291d46_16._value = value_31
                        local_t2p_l613_d8b1291d46_16._state = 0
                    value_21()
                else:
                    def value_32():
                        nonlocal local_t2p_l610_8fcb7e5587_3, local_t2p_l611_023b6f0a0f_4, local_t2p_l612_762577214f_5
                        raise _Break()
                    value_32()
                value_33 = local_t2p_l613_d8b1291d46_16._value if not local_t2p_l613_d8b1291d46_16._state else local_t2p_l613_d8b1291d46_16.get()
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
                if value_34:
                    def value_35():
                        nonlocal local_t2p_l610_8fcb7e5587_3, local_t2p_l611_023b6f0a0f_4, local_t2p_l612_762577214f_5
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_37 = _Cell(value_36)
                        value_38 = local_t2p_l611_023b6f0a0f_4
                        value_39 = _Cell(value_38)
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_37, value_39)
                        value_41 = not (value_40)
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                        local_t2p_l613_d8b1291d46_16._value = value_43
                        local_t2p_l613_d8b1291d46_16._state = 0
                    value_35()
                else:
                    def value_44():
                        nonlocal local_t2p_l610_8fcb7e5587_3, local_t2p_l611_023b6f0a0f_4, local_t2p_l612_762577214f_5
                        raise _Break()
                    value_44()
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
        value_45 = local_t2p_l613_d8b1291d46_16._value if not local_t2p_l613_d8b1291d46_16._state else local_t2p_l613_d8b1291d46_16.get()
        value_46 = value_45
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_50 = "takes an object of state variables to update or a function which returns an object of state variables."
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l614_a15f3c9119_53 = _Cell(value_53)
            value_55 = local_t2p_l614_a15f3c9119_53
            value_56 = value_55
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_56, "Error", True, True)
            raise _Thrown("_exception_e18b50ad06c684", value_57, True)
        else:
            pass
        value_58 = local_t2p_l610_8fcb7e5587_3
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "updater", True)
        local_t2p_l615_35d3ad9da5_59 = value_59
        value_61 = local_t2p_l615_35d3ad9da5_59
        value_62 = "enqueueSetState"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
        local_t2p_l616_95e6760c10_64 = value_64
        value_66 = local_t2p_l615_35d3ad9da5_59
        value_67 = local_t2p_l616_95e6760c10_64
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
        local_t2p_l617_d121c3d9aa_68 = value_68
        value_70 = local_t2p_l617_d121c3d9aa_68
        value_71 = local_t2p_l615_35d3ad9da5_59
        value_72 = local_t2p_l616_95e6760c10_64
        value_73 = local_t2p_l610_8fcb7e5587_3
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l611_023b6f0a0f_4
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l612_762577214f_5
        value_78 = _Cell(value_77)
        value_79 = "setState"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_74, value_76, value_78, value_81], 4)
        local_t2p_l618_d76d2823e2_82 = _Cell(value_82)
        value_84 = local_t2p_l618_d76d2823e2_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_85, True)
        value_87 = value_86
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_88)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8872____0bf046f870 = False
def fn_chunk_react_mjs_t2p_call_8872____0bf046f870(state, local_t2p_l702_aeca9e656a_0, local_t2p_l703_80f3c30de0_1, local_t2p_l704_98633b8250_2, local_t2p_l705_e7f5534963_3, local_t2p_l706_09657225a7_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8872____0bf046f870"
    if not _by_value:
        local_t2p_l702_aeca9e656a_0 = local_t2p_l702_aeca9e656a_0._value if not local_t2p_l702_aeca9e656a_0._state else local_t2p_l702_aeca9e656a_0.get()
        local_t2p_l703_80f3c30de0_1 = local_t2p_l703_80f3c30de0_1._value if not local_t2p_l703_80f3c30de0_1._state else local_t2p_l703_80f3c30de0_1.get()
        local_t2p_l704_98633b8250_2 = local_t2p_l704_98633b8250_2._value if not local_t2p_l704_98633b8250_2._state else local_t2p_l704_98633b8250_2.get()
        local_t2p_l705_e7f5534963_3 = local_t2p_l705_e7f5534963_3._value if not local_t2p_l705_e7f5534963_3._state else local_t2p_l705_e7f5534963_3.get()
        local_t2p_l706_09657225a7_4 = local_t2p_l706_09657225a7_4._value if not local_t2p_l706_09657225a7_4._state else local_t2p_l706_09657225a7_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8872____0bf046f870, unit_a3766c3ec32f
    if not _linked_fn_chunk_react_mjs_t2p_call_8872____0bf046f870:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_0 as unit_a3766c3ec32f
        _linked_fn_chunk_react_mjs_t2p_call_8872____0bf046f870 = True
    try:
        value_6 = local_t2p_l702_aeca9e656a_0
        value_7 = local_t2p_l706_09657225a7_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l703_80f3c30de0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l704_98633b8250_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l705_e7f5534963_3
        value_14 = _Cell(value_13)
        value_15 = unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_fn_8872____3cd5965201(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8954____1632c9cdda = False
def fn_chunk_react_mjs_t2p_call_8954____1632c9cdda(state, local_t2p_l725_4c74794d5e_0, local_t2p_l726_e7c44aaf9c_1, local_t2p_l727_e2574c6b2b_2, local_t2p_l728_caa1846780_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8954____1632c9cdda"
    if not _by_value:
        local_t2p_l725_4c74794d5e_0 = local_t2p_l725_4c74794d5e_0._value if not local_t2p_l725_4c74794d5e_0._state else local_t2p_l725_4c74794d5e_0.get()
        local_t2p_l726_e7c44aaf9c_1 = local_t2p_l726_e7c44aaf9c_1._value if not local_t2p_l726_e7c44aaf9c_1._state else local_t2p_l726_e7c44aaf9c_1.get()
        local_t2p_l727_e2574c6b2b_2 = local_t2p_l727_e2574c6b2b_2._value if not local_t2p_l727_e2574c6b2b_2._state else local_t2p_l727_e2574c6b2b_2.get()
        local_t2p_l728_caa1846780_3 = local_t2p_l728_caa1846780_3._value if not local_t2p_l728_caa1846780_3._state else local_t2p_l728_caa1846780_3.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8954____1632c9cdda, unit_18aded78191e, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_8954____1632c9cdda:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_1 as unit_18aded78191e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_8954____1632c9cdda = True
    try:
        value_5 = local_t2p_l728_caa1846780_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l725_4c74794d5e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l726_e7c44aaf9c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l727_e2574c6b2b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l728_caa1846780_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_18aded78191e.fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b = False
def fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b(state, local_t2p_l1110_fb1984120f_0, local_t2p_l1111_d7942d751b_1, local_t2p_l1112_37cf3d75dc_2, local_t2p_l1113_b2a2107126_3, local_t2p_l1114_b0fac9944d_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b"
    if not _by_value:
        local_t2p_l1110_fb1984120f_0 = local_t2p_l1110_fb1984120f_0._value if not local_t2p_l1110_fb1984120f_0._state else local_t2p_l1110_fb1984120f_0.get()
        local_t2p_l1111_d7942d751b_1 = local_t2p_l1111_d7942d751b_1._value if not local_t2p_l1111_d7942d751b_1._state else local_t2p_l1111_d7942d751b_1.get()
        local_t2p_l1112_37cf3d75dc_2 = local_t2p_l1112_37cf3d75dc_2._value if not local_t2p_l1112_37cf3d75dc_2._state else local_t2p_l1112_37cf3d75dc_2.get()
        local_t2p_l1113_b2a2107126_3 = local_t2p_l1113_b2a2107126_3._value if not local_t2p_l1113_b2a2107126_3._state else local_t2p_l1113_b2a2107126_3.get()
        local_t2p_l1114_b0fac9944d_4 = local_t2p_l1114_b0fac9944d_4._value if not local_t2p_l1114_b0fac9944d_4._state else local_t2p_l1114_b0fac9944d_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b, unit_448534836553, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_12829____f9d9ffea6b = True
    try:
        value_6 = local_t2p_l1110_fb1984120f_0
        value_7 = local_t2p_l1114_b0fac9944d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1111_d7942d751b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1112_37cf3d75dc_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1113_b2a2107126_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1114_b0fac9944d_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_12829____fff5058d66(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_139____80e2483360 = False
def fn_chunk_react_mjs_t2p_fn_139____80e2483360(state, local_t2p_l1564_e5776ec7dd_0, local_t2p_l1565_1c867710b4_1, local_t2p_l1566_95039040d1_2, local_t2p_l1567_78e24b75a8_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_139____80e2483360"
    if not _by_value:
        local_t2p_l1567_78e24b75a8_3 = local_t2p_l1567_78e24b75a8_3._value if not local_t2p_l1567_78e24b75a8_3._state else local_t2p_l1567_78e24b75a8_3.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_139____80e2483360, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_83e8e62558a4, unit_978244ecfe9e, unit_a28d0c353178, unit_a3766c3ec32f, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_139____80e2483360:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_4 as unit_83e8e62558a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_0 as unit_a3766c3ec32f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_139____80e2483360 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "module", True, True)
        local_t2p_l1568_1f96886123_5 = value_5
        value_7 = local_t2p_l1568_1f96886123_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "exports", True, True)
        local_t2p_l1569_796877d639_10 = value_10
        value_12 = local_t2p_l1569_796877d639_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "require_rolldown_runtime", False, True)
        local_t2p_l1570_7c3e50e5c3_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "require_react_production", True, True)
        local_t2p_l1571_b53a56d587_17 = value_17
        value_19 = local_t2p_l1571_b53a56d587_17
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_20, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "require_react", True, True)
        local_t2p_l1572_4daf635c62_22 = value_22
        value_24 = local_t2p_l1572_4daf635c62_22
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_25, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "import_react", True, True)
        local_t2p_l1573_d074ebd4a5_27 = value_27
        value_29 = local_t2p_l1573_d074ebd4a5_27
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "react_default", True, True)
        local_t2p_l1574_538c9becae_32 = value_32
        value_34 = local_t2p_l1574_538c9becae_32
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_35, True)
        value_37 = local_t2p_l1568_1f96886123_5
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1575_20a0f2bf0e_38 = value_38
        value_40 = local_t2p_l1575_20a0f2bf0e_38
        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1576_0335a5efcf_41 = value_41
        value_43 = local_t2p_l1576_0335a5efcf_41
        value_44 = value_43
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "exports", value_44, True)
        value_46 = local_t2p_l1575_20a0f2bf0e_38
        value_47 = value_46
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_37, value_47, True)
        value_49 = local_t2p_l1569_796877d639_10
        value_50 = local_t2p_l1568_1f96886123_5
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "exports", True)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_49, value_52, True)
        value_54 = local_t2p_l1570_7c3e50e5c3_15
        value_55 = local_t2p_l1567_78e24b75a8_3
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_57 = "./client.rolldown-runtime.js"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = _Cell(value_58)
        value_60 = _Vector([value_59], 1)
        local_t2p_l1577_59efa7a20f_60 = _Cell(value_60)
        value_62 = local_t2p_l1577_59efa7a20f_60
        value_63 = value_62
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_55, value_56, value_63, "require", True, True)
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_64, True)
        value_66 = local_t2p_l1571_b53a56d587_17
        value_67 = local_t2p_l1570_7c3e50e5c3_15
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
        local_t2p_l1578_7ac6d9586f_68 = value_68
        value_70 = local_t2p_l1578_7ac6d9586f_68
        value_71 = "t"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_70, value_72, True)
        local_t2p_l1579_8206e46504_73 = value_73
        value_75 = local_t2p_l1578_7ac6d9586f_68
        value_76 = local_t2p_l1579_8206e46504_73
        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_75, value_76, True)
        local_t2p_l1580_1909955480_77 = value_77
        value_79 = local_t2p_l1580_1909955480_77
        value_80 = local_t2p_l1578_7ac6d9586f_68
        value_81 = local_t2p_l1579_8206e46504_73
        def value_82():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_556____3280f10e1f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_82()
            return _Function(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_556____3280f10e1f, invoke, clone, state._function_code(unit_a3766c3ec32f.fn_chunk_react_mjs_t2p_call_556____3280f10e1f), (state, ))
        value_83 = value_82()
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "exports=>{var REACT_ELEMENT_TYPE=Symbol.for(`react.transitional.element`),REACT_PORTAL_TYPE=Symbol.for(`react.portal`),REACT_FRAGMENT_TYPE=Symbol.for(`react.fragment`),REACT_STRICT_MODE_TYPE=Symbol.for(`react.strict_mode`),REACT_PROFILER_TYPE=Symbol.for(`react.profiler`),REACT_CONSUMER_TYPE=Symbol.for(`react.consumer`),REACT_CONTEXT_TYPE=Symbol.for(`react.context`),REACT_FORWARD_REF_TYPE=Symbol.for(`react.forward_ref`),REACT_SUSPENSE_TYPE=Symbol.for(`react.suspense`),REACT_MEMO_TYPE=Symbol.for(`react.memo`),REACT_LAZY_TYPE=Symbol.for(`react.lazy`),REACT_ACTIVITY_TYPE=Symbol.for(`react.activity`),REACT_VIEW_TRANSITION_TYPE=Symbol.for(`react.view_transition`),MAYBE_ITERATOR_SYMBOL=Symbol.iterator;function getIteratorFn(maybeIterable){if(null===maybeIterable||`object`!==typeof maybeIterable)return null;maybeIterable=MAYBE_ITERATOR_SYMBOL&&maybeIterable[MAYBE_ITERATOR_SYMBOL]||maybeIterable[`@@iterator`];return`function`===typeof maybeIterable?maybeIterable:null}var ReactNoopUpdateQueue={isMounted:function(){return!1},enqueueForceUpdate:function(){},enqueueReplaceState:function(){},enqueueSetState:function(){}},assign=Object.assign,emptyObject={};function Component(props,context,updater){this.props=props;this.context=context;this.refs=emptyObject;this.updater=updater||ReactNoopUpdateQueue}Component.prototype.isReactComponent={};Component.prototype.setState=function(partialState,callback){if(`object`!==typeof partialState&&`function`!==typeof partialState&&null!=partialState)throw Error(`takes an object of state variables to update or a function which returns an object of state variables.`);this.updater.enqueueSetState(this,partialState,callback,`setState`)};Component.prototype.forceUpdate=function(callback){this.updater.enqueueForceUpdate(this,callback,`forceUpdate`)};function ComponentDummy(){}ComponentDummy.prototype=Component.prototype;function PureComponent(props,context,updater){this.props=props;this.context=context;this.refs=emptyObject;this.updater=updater||ReactNoopUpdateQueue}var pureComponentPrototype=PureComponent.prototype=new ComponentDummy;pureComponentPrototype.constructor=PureComponent;assign(pureComponentPrototype,Component.prototype);pureComponentPrototype.isPureReactComponent=!0;var isArrayImpl=Array.isArray;function noop(){}var ReactSharedInternals={H:null,A:null,T:null,S:null},hasOwnProperty=Object.prototype.hasOwnProperty;function ReactElement(type,key,props){var refProp=props.ref;return{$$typeof:REACT_ELEMENT_TYPE,type,key,ref:void 0!==refProp?refProp:null,props}}function cloneAndReplaceKey(oldElement,newKey){return ReactElement(oldElement.type,newKey,oldElement.props)}function isValidElement(object){return`object`===typeof object&&null!==object&&object.$$typeof===REACT_ELEMENT_TYPE}function escape(key){var escaperLookup={\"=\":`=0`,\":\":`=2`};return`$`+key.replace(/[=:]/g,function(match){return escaperLookup[match]})}var userProvidedKeyEscapeRegex=/\\/+/g;function getElementKey(element,index){return`object`===typeof element&&null!==element&&null!=element.key?escape(``+element.key):index.toString(36)}function resolveThenable(thenable){switch(thenable.status){case`fulfilled`:return thenable.value;case`rejected`:throw thenable.reason;default:switch(`string`===typeof thenable.status?thenable.then(noop,noop):(thenable.status=`pending`,thenable.then(function(fulfilledValue){`pending`===thenable.status&&(thenable.status=`fulfilled`,thenable.value=fulfilledValue)},function(error){`pending`===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)})),thenable.status){case`fulfilled`:return thenable.value;case`rejected`:throw thenable.reason}}throw thenable}function mapIntoArray(children,array,escapedPrefix,nameSoFar,callback){var type=typeof children;if(`undefined`===type||`boolean`===type)children=null;var invokeCallback=!1;if(null===children)invokeCallback=!0;else switch(type){case`bigint`:case`string`:case`number`:invokeCallback=!0;break;case`object`:switch(children.$$typeof){case REACT_ELEMENT_TYPE:case REACT_PORTAL_TYPE:invokeCallback=!0;break;case REACT_LAZY_TYPE:return invokeCallback=children._init,mapIntoArray(invokeCallback(children._payload),array,escapedPrefix,nameSoFar,callback)}}if(invokeCallback)return callback=callback(children),invokeCallback=``===nameSoFar?`.`+getElementKey(children,0):nameSoFar,isArrayImpl(callback)?(escapedPrefix=``,null!=invokeCallback&&(escapedPrefix=invokeCallback.replace(userProvidedKeyEscapeRegex,`$&/`)+`/`),mapIntoArray(callback,array,escapedPrefix,``,function(c){return c})):null!=callback&&(isValidElement(callback)&&(callback=cloneAndReplaceKey(callback,escapedPrefix+(null==callback.key||children&&children.key===callback.key?``:(``+callback.key).replace(userProvidedKeyEscapeRegex,`$&/`)+`/`)+invokeCallback)),array.push(callback)),1;invokeCallback=0;var nextNamePrefix=``===nameSoFar?`.`:nameSoFar+`:`;if(isArrayImpl(children))for(var i=0;i<children.length;i++)nameSoFar=children[i],type=nextNamePrefix+getElementKey(nameSoFar,i),invokeCallback+=mapIntoArray(nameSoFar,array,escapedPrefix,type,callback);else if(i=getIteratorFn(children),`function`===typeof i)for(children=i.call(children),i=0;!(nameSoFar=children.next()).done;)nameSoFar=nameSoFar.value,type=nextNamePrefix+getElementKey(nameSoFar,i++),invokeCallback+=mapIntoArray(nameSoFar,array,escapedPrefix,type,callback);else if(`object`===type){if(`function`===typeof children.then)return mapIntoArray(resolveThenable(children),array,escapedPrefix,nameSoFar,callback);array=String(children);throw Error(`Objects are not valid as a React child (found: `+(`[object Object]`===array?`object with keys {`+Object.keys(children).join(`, `)+`}`:array)+`). If you meant to render a collection of children, use an array instead.`)}return invokeCallback}function mapChildren(children,func,context){if(null==children)return children;var result=[],count=0;mapIntoArray(children,result,``,``,function(child){return func.call(context,child,count++)});return result}function lazyInitializer(payload){if(-1===payload._status){var ctor=payload._result,thenable=ctor();thenable.then(function(moduleObject){if(0===payload._status||-1===payload._status)payload._status=1,payload._result=moduleObject,void 0===thenable.status&&(thenable.status=`fulfilled`,thenable.value=moduleObject)},function(error){if(0===payload._status||-1===payload._status)payload._status=2,payload._result=error,void 0===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)});-1===payload._status&&(payload._status=0,payload._result=thenable)}if(1===payload._status)return payload._result.default;throw payload._result}var reportGlobalError=`function`===typeof reportError?reportError:function(error){if(`object`===typeof window&&`function`===typeof window.ErrorEvent){var event=new window.ErrorEvent(`error`,{bubbles:!0,cancelable:!0,message:`object`===typeof error&&null!==error&&`string`===typeof error.message?String(error.message):String(error),error});if(!window.dispatchEvent(event))return}else if(`object`===typeof process&&`function`===typeof process.emit){process.emit(`uncaughtException`,error);return}console.error(error)};function startTransition(scope){var prevTransition=ReactSharedInternals.T,currentTransition={};currentTransition.types=null!==prevTransition?prevTransition.types:null;ReactSharedInternals.T=currentTransition;try{var returnValue=scope(),onStartTransitionFinish=ReactSharedInternals.S;null!==onStartTransitionFinish&&onStartTransitionFinish(currentTransition,returnValue);`object`===typeof returnValue&&null!==returnValue&&`function`===typeof returnValue.then&&returnValue.then(noop,reportGlobalError)}catch(error){reportGlobalError(error)}finally{null!==prevTransition&&null!==currentTransition.types&&(prevTransition.types=currentTransition.types),ReactSharedInternals.T=prevTransition}}function addTransitionType(type){var transition=ReactSharedInternals.T;if(null!==transition){var transitionTypes=transition.types;null===transitionTypes?transition.types=[type]:-1===transitionTypes.indexOf(type)&&transitionTypes.push(type)}else startTransition(addTransitionType.bind(null,type))}var Children={map:mapChildren,forEach:function(children,forEachFunc,forEachContext){mapChildren(children,function(){forEachFunc.apply(this,arguments)},forEachContext)},count:function(children){var n=0;mapChildren(children,function(){n++});return n},toArray:function(children){return mapChildren(children,function(child){return child})||[]},only:function(children){if(!isValidElement(children))throw Error(`React.Children.only expected to receive a single React element child.`);return children}};exports.Activity=REACT_ACTIVITY_TYPE;exports.Children=Children;exports.Component=Component;exports.Fragment=REACT_FRAGMENT_TYPE;exports.Profiler=REACT_PROFILER_TYPE;exports.PureComponent=PureComponent;exports.StrictMode=REACT_STRICT_MODE_TYPE;exports.Suspense=REACT_SUSPENSE_TYPE;exports.ViewTransition=REACT_VIEW_TRANSITION_TYPE;exports.__CLIENT_INTERNALS_DO_NOT_USE_OR_WARN_USERS_THEY_CANNOT_UPGRADE=ReactSharedInternals;exports.__COMPILER_RUNTIME={__proto__:null,c:function(size){return ReactSharedInternals.H.useMemoCache(size)}};exports.addTransitionType=addTransitionType;exports.cache=function(fn){return function(){return fn.apply(null,arguments)}};exports.cacheSignal=function(){return null};exports.cloneElement=function(element,config,children){if(null===element||void 0===element)throw Error(`The argument must be a React element, but you passed `+element+`.`);var props=assign({},element.props),key=element.key;if(null!=config)for(propName in void 0!==config.key&&(key=``+config.key),config)!hasOwnProperty.call(config,propName)||`key`===propName||`__self`===propName||`__source`===propName||`ref`===propName&&void 0===config.ref||(props[propName]=config[propName]);var propName=arguments.length-2;if(1===propName)props.children=children;else if(1<propName){for(var childArray=Array(propName),i=0;i<propName;i++)childArray[i]=arguments[i+2];props.children=childArray}return ReactElement(element.type,key,props)};exports.createContext=function(defaultValue){defaultValue={$$typeof:REACT_CONTEXT_TYPE,_currentValue:defaultValue,_currentValue2:defaultValue,_threadCount:0,Provider:null,Consumer:null};defaultValue.Provider=defaultValue;defaultValue.Consumer={$$typeof:REACT_CONSUMER_TYPE,_context:defaultValue};return defaultValue};exports.createElement=function(type,config,children){var propName,props={},key=null;if(null!=config)for(propName in void 0!==config.key&&(key=``+config.key),config)hasOwnProperty.call(config,propName)&&`key`!==propName&&`__self`!==propName&&`__source`!==propName&&(props[propName]=config[propName]);var childrenLength=arguments.length-2;if(1===childrenLength)props.children=children;else if(1<childrenLength){for(var childArray=Array(childrenLength),i=0;i<childrenLength;i++)childArray[i]=arguments[i+2];props.children=childArray}if(type&&type.defaultProps)for(propName in childrenLength=type.defaultProps,childrenLength)void 0===props[propName]&&(props[propName]=childrenLength[propName]);return ReactElement(type,key,props)};exports.createRef=function(){return{current:null}};exports.forwardRef=function(render){return{$$typeof:REACT_FORWARD_REF_TYPE,render}};exports.isValidElement=isValidElement;exports.lazy=function(ctor){return{$$typeof:REACT_LAZY_TYPE,_payload:{_status:-1,_result:ctor},_init:lazyInitializer}};exports.memo=function(type,compare){return{$$typeof:REACT_MEMO_TYPE,type,compare:void 0===compare?null:compare}};exports.startTransition=startTransition;exports.unstable_useCacheRefresh=function(){return ReactSharedInternals.H.useCacheRefresh()};exports.use=function(usable){return ReactSharedInternals.H.use(usable)};exports.useActionState=function(action,initialState,permalink){return ReactSharedInternals.H.useActionState(action,initialState,permalink)};exports.useCallback=function(callback,deps){return ReactSharedInternals.H.useCallback(callback,deps)};exports.useContext=function(Context){return ReactSharedInternals.H.useContext(Context)};exports.useDebugValue=function(){};exports.useDeferredValue=function(value,initialValue){return ReactSharedInternals.H.useDeferredValue(value,initialValue)};exports.useEffect=function(create,deps){return ReactSharedInternals.H.useEffect(create,deps)};exports.useEffectEvent=function(callback){return ReactSharedInternals.H.useEffectEvent(callback)};exports.useId=function(){return ReactSharedInternals.H.useId()};exports.useImperativeHandle=function(ref,create,deps){return ReactSharedInternals.H.useImperativeHandle(ref,create,deps)};exports.useInsertionEffect=function(create,deps){return ReactSharedInternals.H.useInsertionEffect(create,deps)};exports.useLayoutEffect=function(create,deps){return ReactSharedInternals.H.useLayoutEffect(create,deps)};exports.useMemo=function(create,deps){return ReactSharedInternals.H.useMemo(create,deps)};exports.useOptimistic=function(passthrough,reducer){return ReactSharedInternals.H.useOptimistic(passthrough,reducer)};exports.useReducer=function(reducer,initialArg,init){return ReactSharedInternals.H.useReducer(reducer,initialArg,init)};exports.useRef=function(initialValue){return ReactSharedInternals.H.useRef(initialValue)};exports.useState=function(initialState){return ReactSharedInternals.H.useState(initialState)};exports.useSyncExternalStore=function(subscribe,getSnapshot,getServerSnapshot){return ReactSharedInternals.H.useSyncExternalStore(subscribe,getSnapshot,getServerSnapshot)};exports.useTransition=function(){return ReactSharedInternals.H.useTransition()};exports.version=`19.3.1`}", False, True, value_83, True)
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_85], 1)
        local_t2p_l1581_2d87df055c_86 = _Cell(value_86)
        value_88 = local_t2p_l1581_2d87df055c_86
        value_89 = value_88
        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_79, value_80, value_81, value_89, True)
        value_91 = value_90
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_66, value_91, True)
        value_93 = local_t2p_l1572_4daf635c62_22
        value_94 = local_t2p_l1570_7c3e50e5c3_15
        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
        local_t2p_l1582_c8f5bd2fef_95 = value_95
        value_97 = local_t2p_l1582_c8f5bd2fef_95
        value_98 = "t"
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_97, value_99, True)
        local_t2p_l1583_a645ce4491_100 = value_100
        value_102 = local_t2p_l1582_c8f5bd2fef_95
        value_103 = local_t2p_l1583_a645ce4491_100
        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_102, value_103, True)
        local_t2p_l1584_dc044e874b_104 = value_104
        value_106 = local_t2p_l1584_dc044e874b_104
        value_107 = local_t2p_l1582_c8f5bd2fef_95
        value_108 = local_t2p_l1583_a645ce4491_100
        value_109 = local_t2p_l1571_b53a56d587_17
        value_110 = _Cell(value_109)
        def value_111(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_14146____bd61911a0f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_112 = capture0._value if not capture0._state else capture0.get()
                value_113 = _Cell(value_112)
                return value_111(value_113)
            return _Function(unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_14146____bd61911a0f, invoke, clone, state._function_code(unit_83e8e62558a4.fn_chunk_react_mjs_t2p_call_14146____bd61911a0f), (state, capture0,))
        value_114 = value_111(value_110)
        value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(exports,module)=>{module.exports=require_react_production()}", False, True, value_114, True)
        value_116 = _Cell(value_115)
        value_117 = _Vector([value_116], 1)
        local_t2p_l1585_321631bf4c_117 = _Cell(value_117)
        value_119 = local_t2p_l1585_321631bf4c_117
        value_120 = value_119
        value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_106, value_107, value_108, value_120, True)
        value_122 = value_121
        value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_93, value_122, True)
        value_124 = local_t2p_l1573_d074ebd4a5_27
        value_125 = local_t2p_l1570_7c3e50e5c3_15
        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125, True)
        local_t2p_l1586_768e866e13_126 = value_126
        value_128 = local_t2p_l1586_768e866e13_126
        value_129 = "r"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_130, True)
        local_t2p_l1587_003c71ccc2_131 = value_131
        value_133 = local_t2p_l1586_768e866e13_126
        value_134 = local_t2p_l1587_003c71ccc2_131
        value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_133, value_134, True)
        local_t2p_l1588_00f54d98b5_135 = value_135
        value_137 = local_t2p_l1588_00f54d98b5_135
        value_138 = local_t2p_l1586_768e866e13_126
        value_139 = local_t2p_l1587_003c71ccc2_131
        value_140 = local_t2p_l1572_4daf635c62_22
        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_143 = _Vector([], 0)
        local_t2p_l1589_cb5f17c588_143 = _Cell(value_143)
        value_145 = local_t2p_l1589_cb5f17c588_143
        value_146 = value_145
        value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_141, value_142, value_146, "require_react", True, True)
        value_148 = _Cell(value_147)
        value_149 = 1.0
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
        value_151 = _Cell(value_150)
        value_152 = _Vector([value_148, value_151], 2)
        local_t2p_l1590_bf43ab69f7_152 = _Cell(value_152)
        value_154 = local_t2p_l1590_bf43ab69f7_152
        value_155 = value_154
        value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_137, value_138, value_139, value_155, True)
        value_157 = value_156
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_124, value_157, True)
        value_159 = local_t2p_l1574_538c9becae_32
        value_160 = local_t2p_l1573_d074ebd4a5_27
        value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160, True)
        value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_159, value_161, True)
        value_163 = local_t2p_l1568_1f96886123_5
        value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
        local_t2p_l1591_6a01b3a610_164 = value_164
        value_166 = "exports"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        local_t2p_l1592_e56ce52d78_167 = value_167
        value_169 = local_t2p_l1574_538c9becae_32
        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169, True)
        local_t2p_l1593_28a1848bf9_170 = value_170
        value_172 = local_t2p_l1591_6a01b3a610_164
        value_173 = local_t2p_l1592_e56ce52d78_167
        value_174 = local_t2p_l1593_28a1848bf9_170
        value_175 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_172, value_173, value_174, True, True)
        value_176 = local_t2p_l1593_28a1848bf9_170
        value_177 = value_176
        value_178 = value_177
        value_179 = local_t2p_l1568_1f96886123_5
        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "exports", True)
        return value_181
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_182
        return None
    except _Return as returned:
        return returned.value
