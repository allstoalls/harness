# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445 = False
def fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445(state, local_t2p_l544_4bfd037262_0, local_t2p_l545_923cc8f8e1_1, local_t2p_l546_a6850d7b55_2, local_t2p_l547_9596fa1b52_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445"
    if not _by_value:
        local_t2p_l544_4bfd037262_0 = local_t2p_l544_4bfd037262_0._value if not local_t2p_l544_4bfd037262_0._state else local_t2p_l544_4bfd037262_0.get()
        local_t2p_l545_923cc8f8e1_1 = local_t2p_l545_923cc8f8e1_1._value if not local_t2p_l545_923cc8f8e1_1._state else local_t2p_l545_923cc8f8e1_1.get()
        local_t2p_l547_9596fa1b52_3 = local_t2p_l547_9596fa1b52_3._value if not local_t2p_l547_9596fa1b52_3._state else local_t2p_l547_9596fa1b52_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445, unit_071eec8ac670, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_527bbe4445 = True
    try:
        value_5 = local_t2p_l547_9596fa1b52_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l544_4bfd037262_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l545_923cc8f8e1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l547_9596fa1b52_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l547_9596fa1b52_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_a3713df3b1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106 = False
def fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106(state, local_t2p_l583_86a49d153c_0, local_t2p_l584_57f02854f9_1, local_t2p_l585_ac66cdd81c_2, local_t2p_l586_d888c7611e_3, local_t2p_l587_ef53ba7415_4, local_t2p_l588_bc059e6636_5, local_t2p_l589_4a5b73129b_6, local_t2p_l590_c8a82b8591_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106"
    if not _by_value:
        local_t2p_l583_86a49d153c_0 = local_t2p_l583_86a49d153c_0._value if not local_t2p_l583_86a49d153c_0._state else local_t2p_l583_86a49d153c_0.get()
        local_t2p_l584_57f02854f9_1 = local_t2p_l584_57f02854f9_1._value if not local_t2p_l584_57f02854f9_1._state else local_t2p_l584_57f02854f9_1.get()
        local_t2p_l585_ac66cdd81c_2 = local_t2p_l585_ac66cdd81c_2._value if not local_t2p_l585_ac66cdd81c_2._state else local_t2p_l585_ac66cdd81c_2.get()
        local_t2p_l586_d888c7611e_3 = local_t2p_l586_d888c7611e_3._value if not local_t2p_l586_d888c7611e_3._state else local_t2p_l586_d888c7611e_3.get()
        local_t2p_l587_ef53ba7415_4 = local_t2p_l587_ef53ba7415_4._value if not local_t2p_l587_ef53ba7415_4._state else local_t2p_l587_ef53ba7415_4.get()
        local_t2p_l588_bc059e6636_5 = local_t2p_l588_bc059e6636_5._value if not local_t2p_l588_bc059e6636_5._state else local_t2p_l588_bc059e6636_5.get()
        local_t2p_l590_c8a82b8591_7 = local_t2p_l590_c8a82b8591_7._value if not local_t2p_l590_c8a82b8591_7._state else local_t2p_l590_c8a82b8591_7.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106, unit_071eec8ac670, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106 = True
    try:
        value_9 = local_t2p_l583_86a49d153c_0
        value_10 = local_t2p_l584_57f02854f9_1
        value_11 = local_t2p_l585_ac66cdd81c_2
        value_12 = local_t2p_l586_d888c7611e_3
        value_13 = local_t2p_l590_c8a82b8591_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l587_ef53ba7415_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l588_bc059e6636_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l590_c8a82b8591_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_b3d1e55612(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138 = False
def fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138(state, local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2, local_t2p_l614_a15f3c9119_3, local_t2p_l615_35d3ad9da5_4, local_t2p_l616_95e6760c10_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138"
    if not _by_value:
        local_t2p_l611_023b6f0a0f_0 = local_t2p_l611_023b6f0a0f_0._value if not local_t2p_l611_023b6f0a0f_0._state else local_t2p_l611_023b6f0a0f_0.get()
        local_t2p_l612_762577214f_1 = local_t2p_l612_762577214f_1._value if not local_t2p_l612_762577214f_1._state else local_t2p_l612_762577214f_1.get()
        local_t2p_l613_d8b1291d46_2 = local_t2p_l613_d8b1291d46_2._value if not local_t2p_l613_d8b1291d46_2._state else local_t2p_l613_d8b1291d46_2.get()
        local_t2p_l614_a15f3c9119_3 = local_t2p_l614_a15f3c9119_3._value if not local_t2p_l614_a15f3c9119_3._state else local_t2p_l614_a15f3c9119_3.get()
        local_t2p_l616_95e6760c10_5 = local_t2p_l616_95e6760c10_5._value if not local_t2p_l616_95e6760c10_5._state else local_t2p_l616_95e6760c10_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138, unit_51fda80c043a, unit_b3812b289ee3
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_73ebb18138 = True
    try:
        value_7 = local_t2p_l611_023b6f0a0f_0
        value_8 = local_t2p_l612_762577214f_1
        value_9 = local_t2p_l616_95e6760c10_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l613_d8b1291d46_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l614_a15f3c9119_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l616_95e6760c10_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l616_95e6760c10_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l616_95e6760c10_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776(state, local_t2p_l752_f592c34038_0, local_t2p_l753_373fe7cb50_1, local_t2p_l754_13cbea76dc_2, local_t2p_l755_ee96717f92_3, local_t2p_l756_af3588b420_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776"
    if not _by_value:
        local_t2p_l752_f592c34038_0 = local_t2p_l752_f592c34038_0._value if not local_t2p_l752_f592c34038_0._state else local_t2p_l752_f592c34038_0.get()
        local_t2p_l753_373fe7cb50_1 = local_t2p_l753_373fe7cb50_1._value if not local_t2p_l753_373fe7cb50_1._state else local_t2p_l753_373fe7cb50_1.get()
        local_t2p_l754_13cbea76dc_2 = local_t2p_l754_13cbea76dc_2._value if not local_t2p_l754_13cbea76dc_2._state else local_t2p_l754_13cbea76dc_2.get()
        local_t2p_l755_ee96717f92_3 = local_t2p_l755_ee96717f92_3._value if not local_t2p_l755_ee96717f92_3._state else local_t2p_l755_ee96717f92_3.get()
        local_t2p_l756_af3588b420_4 = local_t2p_l756_af3588b420_4._value if not local_t2p_l756_af3588b420_4._state else local_t2p_l756_af3588b420_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776, unit_51912b912434, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ed2f07b776 = True
    try:
        value_6 = local_t2p_l752_f592c34038_0
        value_7 = local_t2p_l756_af3588b420_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l753_373fe7cb50_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l754_13cbea76dc_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l755_ee96717f92_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l756_af3588b420_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_931eab996f = False
def fn____npm_cache_packages_087394cbb9aede56c3_931eab996f(state, local_t2p_l771_ef86241590_0, local_t2p_l772_01e028b4d2_1, local_t2p_l773_25a2d54c13_2, local_t2p_l774_f1bfee5ad1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_931eab996f"
    if not _by_value:
        local_t2p_l771_ef86241590_0 = local_t2p_l771_ef86241590_0._value if not local_t2p_l771_ef86241590_0._state else local_t2p_l771_ef86241590_0.get()
        local_t2p_l772_01e028b4d2_1 = local_t2p_l772_01e028b4d2_1._value if not local_t2p_l772_01e028b4d2_1._state else local_t2p_l772_01e028b4d2_1.get()
        local_t2p_l773_25a2d54c13_2 = local_t2p_l773_25a2d54c13_2._value if not local_t2p_l773_25a2d54c13_2._state else local_t2p_l773_25a2d54c13_2.get()
        local_t2p_l774_f1bfee5ad1_3 = local_t2p_l774_f1bfee5ad1_3._value if not local_t2p_l774_f1bfee5ad1_3._state else local_t2p_l774_f1bfee5ad1_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_931eab996f, unit_51fda80c043a, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_931eab996f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_931eab996f = True
    try:
        value_5 = local_t2p_l774_f1bfee5ad1_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l771_ef86241590_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l772_01e028b4d2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l773_25a2d54c13_2
        value_12 = local_t2p_l774_f1bfee5ad1_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = _Cell(value_13)
        value_15 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_4112828e1a(state, value_6, value_8, value_10, value_11, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207(state, local_t2p_l863_185c50f04b_0, local_t2p_l864_9b48ecaf9c_1, local_t2p_l865_9958778c42_2, local_t2p_l866_cb98f1d38d_3, local_t2p_l867_d5f4830ac0_4, local_t2p_l868_2819ecb2dc_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207"
    if not _by_value:
        local_t2p_l863_185c50f04b_0 = local_t2p_l863_185c50f04b_0._value if not local_t2p_l863_185c50f04b_0._state else local_t2p_l863_185c50f04b_0.get()
        local_t2p_l864_9b48ecaf9c_1 = local_t2p_l864_9b48ecaf9c_1._value if not local_t2p_l864_9b48ecaf9c_1._state else local_t2p_l864_9b48ecaf9c_1.get()
        local_t2p_l865_9958778c42_2 = local_t2p_l865_9958778c42_2._value if not local_t2p_l865_9958778c42_2._state else local_t2p_l865_9958778c42_2.get()
        local_t2p_l866_cb98f1d38d_3 = local_t2p_l866_cb98f1d38d_3._value if not local_t2p_l866_cb98f1d38d_3._state else local_t2p_l866_cb98f1d38d_3.get()
        local_t2p_l868_2819ecb2dc_5 = local_t2p_l868_2819ecb2dc_5._value if not local_t2p_l868_2819ecb2dc_5._state else local_t2p_l868_2819ecb2dc_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207, unit_51fda80c043a, unit_d6ab9f6c6ccb
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ff502a3207 = True
    try:
        value_7 = local_t2p_l863_185c50f04b_0
        value_8 = local_t2p_l864_9b48ecaf9c_1
        value_9 = local_t2p_l868_2819ecb2dc_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l865_9958778c42_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l866_cb98f1d38d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l868_2819ecb2dc_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_b1fd4820b4(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f76dae812c = False
def fn____npm_cache_packages_087394cbb9aede56c3_f76dae812c(state, local_t2p_l929_04d031ed53_0, local_t2p_l930_8fc8a77fd2_1, local_t2p_l931_ee078de018_2, local_t2p_l932_91bedf4b7a_3, local_t2p_l933_33669da8e1_4, local_t2p_l934_aad8be63d6_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f76dae812c"
    if not _by_value:
        local_t2p_l929_04d031ed53_0 = local_t2p_l929_04d031ed53_0._value if not local_t2p_l929_04d031ed53_0._state else local_t2p_l929_04d031ed53_0.get()
        local_t2p_l930_8fc8a77fd2_1 = local_t2p_l930_8fc8a77fd2_1._value if not local_t2p_l930_8fc8a77fd2_1._state else local_t2p_l930_8fc8a77fd2_1.get()
        local_t2p_l934_aad8be63d6_5 = local_t2p_l934_aad8be63d6_5._value if not local_t2p_l934_aad8be63d6_5._state else local_t2p_l934_aad8be63d6_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f76dae812c, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f76dae812c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f76dae812c = True
    try:
        value_7 = local_t2p_l929_04d031ed53_0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _Vector([], 0)
        local_t2p_l935_a115a2bb49_9 = _Cell(value_9)
        value_11 = local_t2p_l935_a115a2bb49_9
        value_12 = local_t2p_l934_aad8be63d6_5
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_11, value_12, True)
        value_14 = local_t2p_l935_a115a2bb49_9
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_15, "set", True, True)
        value_17 = local_t2p_l930_8fc8a77fd2_1
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = _Vector([], 0)
        local_t2p_l936_06c9f58fca_20 = _Cell(value_20)
        value_22 = local_t2p_l936_06c9f58fca_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_23, "setItem", True, True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2(state, local_t2p_l1343_5f626a2bcc_0, local_t2p_l1344_a1f778db97_1, local_t2p_l1345_5857ac74f1_2, local_t2p_l1346_ad29a86e6d_3, local_t2p_l1347_9a48aa4f2f_4, local_t2p_l1348_742556e8e3_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2"
    if not _by_value:
        local_t2p_l1343_5f626a2bcc_0 = local_t2p_l1343_5f626a2bcc_0._value if not local_t2p_l1343_5f626a2bcc_0._state else local_t2p_l1343_5f626a2bcc_0.get()
        local_t2p_l1344_a1f778db97_1 = local_t2p_l1344_a1f778db97_1._value if not local_t2p_l1344_a1f778db97_1._state else local_t2p_l1344_a1f778db97_1.get()
        local_t2p_l1345_5857ac74f1_2 = local_t2p_l1345_5857ac74f1_2._value if not local_t2p_l1345_5857ac74f1_2._state else local_t2p_l1345_5857ac74f1_2.get()
        local_t2p_l1346_ad29a86e6d_3 = local_t2p_l1346_ad29a86e6d_3._value if not local_t2p_l1346_ad29a86e6d_3._state else local_t2p_l1346_ad29a86e6d_3.get()
        local_t2p_l1348_742556e8e3_5 = local_t2p_l1348_742556e8e3_5._value if not local_t2p_l1348_742556e8e3_5._state else local_t2p_l1348_742556e8e3_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2, unit_51fda80c043a, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_610f8c26d2 = True
    try:
        value_7 = local_t2p_l1343_5f626a2bcc_0
        value_8 = local_t2p_l1344_a1f778db97_1
        value_9 = local_t2p_l1348_742556e8e3_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1345_5857ac74f1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1346_ad29a86e6d_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1348_742556e8e3_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_15, 0.0, True)
        value_17 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_5912c88b91(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20 = False
def fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20(state, local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1, local_t2p_l1654_2f434f69d8_2, local_t2p_l1655_2e621b3027_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20"
    if not _by_value:
        local_t2p_l1652_9702237bc9_0 = local_t2p_l1652_9702237bc9_0._value if not local_t2p_l1652_9702237bc9_0._state else local_t2p_l1652_9702237bc9_0.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8f310f1a20 = True
    try:
        value_5 = local_t2p_l1652_9702237bc9_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb = False
def fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "toThenable", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
