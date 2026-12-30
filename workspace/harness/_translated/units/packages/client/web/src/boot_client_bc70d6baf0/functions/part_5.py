# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_d32f1494ee = False
def fn_packages_client_web_src_boot_client_ts_t_d32f1494ee(state, local_t2p_l26_3953cfda15_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_d32f1494ee"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_d32f1494ee, unit_a28d0c353178, unit_d2858cf93062
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_d32f1494ee:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        _linked_fn_packages_client_web_src_boot_client_ts_t_d32f1494ee = True
    try:
        value_2 = local_t2p_l26_3953cfda15_0
        value_3 = local_t2p_l26_3953cfda15_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_37dce35df4(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_37dce35df4, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_37dce35df4), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b523850d7e = False
def fn_packages_client_web_src_boot_client_ts_t_b523850d7e(state, local_t2p_l54_0591951947_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b523850d7e"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b523850d7e, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b523850d7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_b523850d7e = True
    try:
        value_2 = local_t2p_l54_0591951947_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "onEntryState_2503", True)
        local_t2p_l55_88de113ff7_3 = value_3
        value_5 = local_t2p_l55_88de113ff7_3
        value_6 = value_5.tag
        value_7 = value_6 == 0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l55_88de113ff7_3
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_8 = value_11
        if value_8:
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_12 = value_13
        else:
            value_14 = local_t2p_l55_88de113ff7_3
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = local_t2p_l54_0591951947_0
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, "name_2904", True)
            value_18 = _Cell(value_17)
            value_19 = "loading"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = _Cell(value_20)
            value_22 = _Vector([value_18, value_21], 2)
            local_t2p_l56_3eec12e389_22 = _Cell(value_22)
            value_24 = local_t2p_l56_3eec12e389_22
            value_25 = value_24
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_25, "onEntryState", True, True)
            value_12 = value_26
        value_27 = value_12
        value_28 = local_t2p_l54_0591951947_0
        def value_29():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8(state, _Cell(argument0))
            def clone():
                return value_29()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_032f19edb8), (state, ))
        value_30 = value_29()
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b39232292b = False
def fn_packages_client_web_src_boot_client_ts_t_b39232292b(state, local_t2p_l57_b6d032597d_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b39232292b"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b39232292b, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b39232292b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_b39232292b = True
    try:
        value_2 = local_t2p_l57_b6d032597d_0
        value_3 = local_t2p_l57_b6d032597d_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "name_2904", value_4, True)
        value_6 = local_t2p_l57_b6d032597d_0
        def value_7():
            def invoke(argument0):
                return fn_packages_client_web_src_boot_client_ts_t_b523850d7e(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_b523850d7e, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_b523850d7e), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_e1341f47e9 = False
def fn_packages_client_web_src_boot_client_ts_t_e1341f47e9(state, local_t2p_l130_57da4bd172_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_e1341f47e9"
    if not _by_value:
        local_t2p_l130_57da4bd172_0 = local_t2p_l130_57da4bd172_0._value if not local_t2p_l130_57da4bd172_0._state else local_t2p_l130_57da4bd172_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_e1341f47e9, unit_51fda80c043a, unit_6c5cccf173a0, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d2858cf93062, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_e1341f47e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_e1341f47e9 = True
    try:
        value_2 = local_t2p_l130_57da4bd172_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "warn_4382", True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = "web boot: warning: "
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l130_57da4bd172_0
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "failures_4483", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "length", True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l131_8161343142_13 = _Cell(value_13)
        value_15 = local_t2p_l131_8161343142_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_16, "String", True, True)
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_17, True)
        value_19 = " "
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_20, True)
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_6, value_21, True)
        def value_23():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_21e994f4c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_23()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_21e994f4c0, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_21e994f4c0), (state, ))
        value_24 = value_23()
        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_boot_client_ts:6206", "entryNoun", 1.0, "", True, True, value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = local_t2p_l130_57da4bd172_0
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, "failures_4483", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "length", True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l132_5f21fb8a24_31 = _Cell(value_31)
        value_33 = local_t2p_l132_5f21fb8a24_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_25, value_26, value_34, "entryNoun", True, True)
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_35, True)
        value_37 = " did not activate\n"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_38, True)
        value_40 = local_t2p_l130_57da4bd172_0
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, "lines_5937", True)
        local_t2p_l133_93c8fd8dd5_41 = value_41
        value_43 = local_t2p_l133_93c8fd8dd5_41
        value_44 = "join"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l134_a802cd0be7_46 = value_46
        value_48 = local_t2p_l133_93c8fd8dd5_41
        value_49 = local_t2p_l134_a802cd0be7_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l135_096085a258_50 = value_50
        value_52 = local_t2p_l135_096085a258_50
        value_53 = local_t2p_l133_93c8fd8dd5_41
        value_54 = local_t2p_l134_a802cd0be7_46
        value_55 = "\n"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l136_ae846fa7aa_58 = _Cell(value_58)
        value_60 = local_t2p_l136_ae846fa7aa_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_61, True)
        value_63 = value_62
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_63, True)
        value_65 = ""
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
        value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_64, value_66, True)
        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_67, True)
        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_22, value_68, True)
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l137_81d478ef98_71 = _Cell(value_71)
        value_73 = local_t2p_l137_81d478ef98_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_3, value_4, value_74, "warn", True, True)
        value_76 = local_t2p_l130_57da4bd172_0
        def value_77():
            def invoke(argument0):
                return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_381c23c06d(state, _Cell(argument0))
            def clone():
                return value_77()
            return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_381c23c06d, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_381c23c06d), (state, ))
        value_78 = value_77()
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_76, value_78, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_6c15538505 = False
def fn_packages_client_web_src_boot_client_ts_t_6c15538505(state, local_t2p_l155_a896252f35_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_6c15538505"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_6c15538505, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_6c15538505:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_6c15538505 = True
    try:
        value_2 = local_t2p_l155_a896252f35_0
        value_3 = local_t2p_l155_a896252f35_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6 = False
def fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6(state, local_t2p_l207_f203ca8f52_0, local_t2p_l208_22c452a454_1, local_t2p_l209_724b6680cc_2, local_t2p_l210_0f00f135c2_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6"
    if not _by_value:
        local_t2p_l210_0f00f135c2_3 = local_t2p_l210_0f00f135c2_3._value if not local_t2p_l210_0f00f135c2_3._state else local_t2p_l210_0f00f135c2_3.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_b302c8ce0eaa, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_client_ts_t_1f3c6945e6 = True
    try:
        value_5 = state.global_packages_client_web_src_boot_client_ts_r_e278dab6be
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "requiredClientEntryNames", True)
        local_t2p_l211_804722c2e7_6 = value_6
        value_8 = local_t2p_l211_804722c2e7_6
        value_9 = "has"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l212_c44a312e45_11 = value_11
        value_13 = local_t2p_l211_804722c2e7_6
        value_14 = local_t2p_l212_c44a312e45_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l213_82c75efeee_15 = value_15
        value_17 = local_t2p_l213_82c75efeee_15
        value_18 = local_t2p_l211_804722c2e7_6
        value_19 = local_t2p_l212_c44a312e45_11
        value_20 = local_t2p_l210_0f00f135c2_3
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l214_0cab2ba1c0_22 = _Cell(value_22)
        value_24 = local_t2p_l214_0cab2ba1c0_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_5f5986cffd = False
def fn_packages_client_web_src_boot_client_ts_t_5f5986cffd(state, local_t2p_l223_5ab93ccfa9_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_5f5986cffd"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_0 = local_t2p_l223_5ab93ccfa9_0._value if not local_t2p_l223_5ab93ccfa9_0._state else local_t2p_l223_5ab93ccfa9_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_5f5986cffd, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cfff9b7372dd, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_5f5986cffd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_5f5986cffd = True
    try:
        value_2 = local_t2p_l223_5ab93ccfa9_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "failures_4483", True)
        local_t2p_l224_cf6aece5de_3 = value_3
        value_5 = local_t2p_l224_cf6aece5de_3
        value_6 = "push"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l225_a8efe57cb0_8 = value_8
        value_10 = local_t2p_l224_cf6aece5de_3
        value_11 = local_t2p_l225_a8efe57cb0_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l226_6c9e9c148d_12 = value_12
        value_14 = local_t2p_l226_6c9e9c148d_12
        value_15 = local_t2p_l224_cf6aece5de_3
        value_16 = local_t2p_l225_a8efe57cb0_8
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l227_2d4d13c241_17 = value_17
        value_19 = local_t2p_l227_2d4d13c241_17
        value_20 = local_t2p_l223_5ab93ccfa9_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "name_4589", True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "name", value_21, True)
        value_23 = local_t2p_l227_2d4d13c241_17
        value_24 = "pending (waiting for service"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = local_t2p_l223_5ab93ccfa9_0
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, "missing_5058", True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "length", True)
        value_29 = 1.0
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_30, True)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_36 = ""
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
            value_35 = value_37
        else:
            value_38 = "s"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_35 = value_39
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_35, True)
        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_25, value_40, True)
        value_42 = ": "
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = local_t2p_l223_5ab93ccfa9_0
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_44, "missing_5058", True)
        local_t2p_l228_6a7fb1bc94_45 = value_45
        value_47 = local_t2p_l228_6a7fb1bc94_45
        value_48 = "join"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
        local_t2p_l229_5aaa784563_50 = value_50
        value_52 = local_t2p_l228_6a7fb1bc94_45
        value_53 = local_t2p_l229_5aaa784563_50
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
        local_t2p_l230_8e22a7c75d_54 = value_54
        value_56 = local_t2p_l230_8e22a7c75d_54
        value_57 = local_t2p_l228_6a7fb1bc94_45
        value_58 = local_t2p_l229_5aaa784563_50
        value_59 = ", "
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_61], 1)
        local_t2p_l231_a364d5672e_62 = _Cell(value_62)
        value_64 = local_t2p_l231_a364d5672e_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_65, True)
        value_67 = value_66
        local_t2p_l232_30d45adcf1_67 = value_67
        value_69 = local_t2p_l232_30d45adcf1_67
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_72 = local_t2p_l232_30d45adcf1_67
            value_71 = value_72
        else:
            value_73 = "unknown"
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
            value_71 = value_74
        value_75 = value_71
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_75, True)
        value_77 = ")"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_76, value_78, True)
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_43, value_79, True)
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_80, True)
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "reason", value_81, True)
        value_83 = local_t2p_l227_2d4d13c241_17
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_85], 1)
        local_t2p_l233_e0ea624ee3_86 = _Cell(value_86)
        value_88 = local_t2p_l233_e0ea624ee3_86
        value_89 = value_88
        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_89, True)
        value_91 = value_90
        value_92 = local_t2p_l223_5ab93ccfa9_0
        def value_93():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d(state, _Cell(argument0))
            def clone():
                return value_93()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_661857332d), (state, ))
        value_94 = value_93()
        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_92, value_94, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_21a794886f = False
def fn_packages_client_web_src_boot_client_ts_t_21a794886f(state, local_t2p_l271_bf8de92c10_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_21a794886f"
    if not _by_value:
        local_t2p_l271_bf8de92c10_0 = local_t2p_l271_bf8de92c10_0._value if not local_t2p_l271_bf8de92c10_0._state else local_t2p_l271_bf8de92c10_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_21a794886f, unit_232313f05355, unit_6c5cccf173a0, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_21a794886f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_21a794886f = True
    try:
        value_2 = local_t2p_l271_bf8de92c10_0
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:5348:5402:objectLiteral", value_3, True)
        value_5 = local_t2p_l271_bf8de92c10_0
        def value_6():
            def invoke(argument0):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13(state, _Cell(argument0))
            def clone():
                return value_6()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_ee0dd7db13), (state, ))
        value_7 = value_6()
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c = False
def fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c(state, local_t2p_l328_670452ffce_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c"
    if not _by_value:
        local_t2p_l328_670452ffce_0 = local_t2p_l328_670452ffce_0._value if not local_t2p_l328_670452ffce_0._state else local_t2p_l328_670452ffce_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c, unit_a28d0c353178, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_26a8f13c7c = True
    try:
        value_2 = local_t2p_l328_670452ffce_0
        value_3 = local_t2p_l328_670452ffce_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "warn_4382", value_4, True)
        value_6 = local_t2p_l328_670452ffce_0
        def value_7():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_af5d42c7d2), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a = False
def fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a(state, local_t2p_l350_8dda48208b_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a"
    if not _by_value:
        local_t2p_l350_8dda48208b_0 = local_t2p_l350_8dda48208b_0._value if not local_t2p_l350_8dda48208b_0._state else local_t2p_l350_8dda48208b_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a, unit_6c5cccf173a0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_fb2a44a26a = True
    try:
        value_2 = local_t2p_l350_8dda48208b_0
        value_3 = "failed"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l350_8dda48208b_0
        def value_7():
            def invoke(argument0):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_e1a488a0c1), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value
