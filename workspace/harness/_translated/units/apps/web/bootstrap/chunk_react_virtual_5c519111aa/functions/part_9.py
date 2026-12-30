# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7 = False
def fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
        local_t2p_l66_5e235f308e_2 = local_t2p_l66_5e235f308e_2._value if not local_t2p_l66_5e235f308e_2._state else local_t2p_l66_5e235f308e_2.get()
        local_t2p_l67_c324e1f797_3 = local_t2p_l67_c324e1f797_3._value if not local_t2p_l67_c324e1f797_3._state else local_t2p_l67_c324e1f797_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7, unit_51fda80c043a, unit_8ce6fe68a7a5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7 = True
    try:
        value_5 = local_t2p_l67_c324e1f797_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l64_adcd6ff785_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l65_f9c133897b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l66_5e235f308e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l67_c324e1f797_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l67_c324e1f797_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l67_c324e1f797_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb = False
def fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, local_t2p_l162_8080691cd2_4, local_t2p_l163_2b47db7f96_5, local_t2p_l164_eedf7b2887_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb"
    if not _by_value:
        local_t2p_l162_8080691cd2_4 = local_t2p_l162_8080691cd2_4._value if not local_t2p_l162_8080691cd2_4._state else local_t2p_l162_8080691cd2_4.get()
        local_t2p_l164_eedf7b2887_6 = local_t2p_l164_eedf7b2887_6._value if not local_t2p_l164_eedf7b2887_6._state else local_t2p_l164_eedf7b2887_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb, unit_3d0c4d3b503e, unit_58f9b655bc45, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "low", True, True)
        local_t2p_l165_e9f40e69ab_8 = value_8
        value_10 = local_t2p_l165_e9f40e69ab_8
        value_11 = 0.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12, True)
        while True:
            value_14 = local_t2p_l165_e9f40e69ab_8
            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
            value_16 = local_t2p_l163_2b47db7f96_5._value if not local_t2p_l163_2b47db7f96_5._state else local_t2p_l163_2b47db7f96_5.get()
            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_15, value_16, "Le", True)
            value_18 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "middle", False, True)
                local_t2p_l166_17780fbaaa_22 = value_22
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "currentValue", False, True)
                local_t2p_l167_539316a31d_24 = value_24
                value_26 = local_t2p_l166_17780fbaaa_22
                value_27 = local_t2p_l165_e9f40e69ab_8
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
                value_29 = local_t2p_l163_2b47db7f96_5._value if not local_t2p_l163_2b47db7f96_5._state else local_t2p_l163_2b47db7f96_5.get()
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_29, True)
                value_31 = 2.0
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_30, value_32, True)
                value_34 = 0.0
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                value_36 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_33, value_35, True)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_36, True)
                value_38 = local_t2p_l167_539316a31d_24
                value_39 = local_t2p_l162_8080691cd2_4
                value_40 = local_t2p_l166_17780fbaaa_22
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
                value_42 = 2.0
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_41, value_43, True)
                value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_39, value_44, True)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_45, True)
                value_47 = local_t2p_l167_539316a31d_24
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
                value_49 = local_t2p_l164_eedf7b2887_6
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_48, value_49, "Lt", True)
                value_51 = value_50
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
                if value_53:
                    value_54 = local_t2p_l166_17780fbaaa_22
                    value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
                    value_56 = 1.0
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_55, value_57, True)
                    local_t2p_l168_b0cb593167_58 = value_58
                    value_60 = local_t2p_l165_e9f40e69ab_8
                    value_61 = local_t2p_l168_b0cb593167_58
                    value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_60, value_61, True)
                    value_63 = local_t2p_l168_b0cb593167_58
                    value_64 = value_63
                    value_65 = value_64
                else:
                    value_66 = local_t2p_l167_539316a31d_24
                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
                    value_68 = local_t2p_l164_eedf7b2887_6
                    value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_67, value_68, "Gt", True)
                    value_70 = value_69
                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
                    if value_72:
                        value_73 = local_t2p_l166_17780fbaaa_22
                        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
                        value_75 = 1.0
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_74, value_76, True)
                        local_t2p_l169_cfb1510321_77 = value_77
                        value_79 = local_t2p_l169_cfb1510321_77
                        local_t2p_l163_2b47db7f96_5._value = value_79
                        local_t2p_l163_2b47db7f96_5._state = 0
                        value_80 = local_t2p_l169_cfb1510321_77
                        value_81 = value_80
                        value_82 = value_81
                    else:
                        value_83 = local_t2p_l166_17780fbaaa_22
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
                        return value_84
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
        value_85 = local_t2p_l165_e9f40e69ab_8
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = 0.0
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
        value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_86, value_88, "Gt", True)
        value_90 = value_89
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
        if value_92:
            value_94 = local_t2p_l165_e9f40e69ab_8
            value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94, True)
            value_96 = 1.0
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_95, value_97, True)
            value_93 = value_98
        else:
            value_99 = 0.0
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
            value_93 = value_100
        return value_93
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad = False
def fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, local_t2p_l200_41909c15b8_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad"
    if not _by_value:
        local_t2p_l196_c7afb23433_0 = local_t2p_l196_c7afb23433_0._value if not local_t2p_l196_c7afb23433_0._state else local_t2p_l196_c7afb23433_0.get()
        local_t2p_l200_41909c15b8_4 = local_t2p_l200_41909c15b8_4._value if not local_t2p_l200_41909c15b8_4._state else local_t2p_l200_41909c15b8_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad = True
    try:
        value_6 = local_t2p_l200_41909c15b8_4
        value_7 = local_t2p_l196_c7afb23433_0
        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_6, value_7, "Ge", True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba = False
def fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2, local_t2p_l293_f687b2b006_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba"
    if not _by_value:
        local_t2p_l290_3751000242_0 = local_t2p_l290_3751000242_0._value if not local_t2p_l290_3751000242_0._state else local_t2p_l290_3751000242_0.get()
        local_t2p_l291_5809a249c8_1 = local_t2p_l291_5809a249c8_1._value if not local_t2p_l291_5809a249c8_1._state else local_t2p_l291_5809a249c8_1.get()
        local_t2p_l293_f687b2b006_3 = local_t2p_l293_f687b2b006_3._value if not local_t2p_l293_f687b2b006_3._state else local_t2p_l293_f687b2b006_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba, unit_51fda80c043a, unit_7ec2e00a4d29
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba = True
    try:
        value_5 = local_t2p_l293_f687b2b006_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l290_3751000242_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l291_5809a249c8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l293_f687b2b006_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0 = False
def fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0(state, local_t2p_l490_58e23165ad_0, local_t2p_l491_126243e8fb_1, local_t2p_l492_e3178678e3_2, local_t2p_l493_fa8f39ed4f_3, local_t2p_l494_ab787e6efb_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0"
    if not _by_value:
        local_t2p_l490_58e23165ad_0 = local_t2p_l490_58e23165ad_0._value if not local_t2p_l490_58e23165ad_0._state else local_t2p_l490_58e23165ad_0.get()
        local_t2p_l491_126243e8fb_1 = local_t2p_l491_126243e8fb_1._value if not local_t2p_l491_126243e8fb_1._state else local_t2p_l491_126243e8fb_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0 = True
    try:
        value_6 = local_t2p_l490_58e23165ad_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l491_126243e8fb_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l495_67f356c5ec_12 = _Cell(value_12)
        value_14 = local_t2p_l495_67f356c5ec_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_15, "applyDirectStyles", True, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39(state, local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39"
    if not _by_value:
        local_t2p_l758_dbb6fcd482_3 = local_t2p_l758_dbb6fcd482_3._value if not local_t2p_l758_dbb6fcd482_3._state else local_t2p_l758_dbb6fcd482_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "start", False, True)
        local_t2p_l759_cb36c8a1f3_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "len", False, True)
        local_t2p_l760_affd952862_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arr", False, True)
        local_t2p_l761_f1fa3d661f_9 = value_9
        value_11 = local_t2p_l759_cb36c8a1f3_5
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l762_958dc011ef_12 = value_12
        value_14 = local_t2p_l762_958dc011ef_12
        value_15 = "max"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l763_8a8c0ae1d2_17 = value_17
        value_19 = local_t2p_l762_958dc011ef_12
        value_20 = local_t2p_l763_8a8c0ae1d2_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l764_cc48d4c60a_21 = value_21
        value_23 = local_t2p_l764_cc48d4c60a_21
        value_24 = local_t2p_l762_958dc011ef_12
        value_25 = local_t2p_l763_8a8c0ae1d2_17
        value_26 = local_t2p_l758_dbb6fcd482_3
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "startIndex", True)
        value_28 = local_t2p_l758_dbb6fcd482_3
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "overscan", True)
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_27, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = 0.0
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_31, value_34], 2)
        local_t2p_l765_375e29e749_35 = _Cell(value_35)
        value_37 = local_t2p_l765_375e29e749_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_38, True)
        value_40 = value_39
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_40, True)
        value_42 = local_t2p_l760_affd952862_7
        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l766_b9767ceb6a_43 = value_43
        value_45 = local_t2p_l766_b9767ceb6a_43
        value_46 = "min"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
        local_t2p_l767_4e0b331f2b_48 = value_48
        value_50 = local_t2p_l766_b9767ceb6a_43
        value_51 = local_t2p_l767_4e0b331f2b_48
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
        local_t2p_l768_78a200b398_52 = value_52
        value_54 = local_t2p_l768_78a200b398_52
        value_55 = local_t2p_l766_b9767ceb6a_43
        value_56 = local_t2p_l767_4e0b331f2b_48
        value_57 = local_t2p_l758_dbb6fcd482_3
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "endIndex", True)
        value_59 = local_t2p_l758_dbb6fcd482_3
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "overscan", True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_58, value_60, True)
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l758_dbb6fcd482_3
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "count", True)
        value_65 = 1.0
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
        value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_64, value_66, True)
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_62, value_68], 2)
        local_t2p_l769_9461ad846f_69 = _Cell(value_69)
        value_71 = local_t2p_l769_9461ad846f_69
        value_72 = value_71
        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_72, True)
        value_74 = value_73
        value_75 = local_t2p_l759_cb36c8a1f3_5
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_74, value_76, True)
        value_78 = 1.0
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_78,))
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_77, value_79, True)
        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_80, True)
        value_82 = local_t2p_l761_f1fa3d661f_9
        value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        value_84 = local_t2p_l760_affd952862_7
        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
        value_86 = _Cell(value_85)
        value_87 = _Vector([value_86], 1)
        local_t2p_l770_844ab64cac_87 = _Cell(value_87)
        value_89 = local_t2p_l770_844ab64cac_87
        value_90 = value_89
        value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_83, value_90, True)
        value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_91, True)
        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l771_ef86241590_93 = _Cell(value_93)
        value_95 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
        value_96 = 0.0
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_96,))
        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_97, True)
        value_99 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_99, True)
        local_t2p_l771_ef86241590_93._value = value_100
        local_t2p_l771_ef86241590_93._state = 0
        while True:
            value_101 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
            value_103 = local_t2p_l760_affd952862_7
            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
            value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_102, value_104, "Lt", True)
            value_106 = value_105
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
            value_109 = value_108
            if not value_109:
                break
            try:
                value_110 = local_t2p_l761_f1fa3d661f_9
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
                local_t2p_l772_01e028b4d2_111 = value_111
                value_113 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
                local_t2p_l773_25a2d54c13_114 = value_114
                value_116 = local_t2p_l759_cb36c8a1f3_5
                value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
                value_118 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118, True)
                value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_117, value_119, True)
                local_t2p_l774_f1bfee5ad1_120 = value_120
                value_122 = local_t2p_l772_01e028b4d2_111
                value_123 = local_t2p_l773_25a2d54c13_114
                value_124 = local_t2p_l774_f1bfee5ad1_120
                value_125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_122, value_123, value_124, True, True)
                value_126 = local_t2p_l774_f1bfee5ad1_120
                value_127 = value_126
                value_128 = value_127
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_129 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_129, True)
                local_t2p_l771_ef86241590_93._value = value_130
                local_t2p_l771_ef86241590_93._state = 0
                value_131 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_131, "i", True)
                value_133 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_132, True)
                local_t2p_l775_706758f197_133 = value_133
                value_135 = local_t2p_l775_706758f197_133
                value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_135, 1.0, True)
                local_t2p_l776_8a3d472d54_136 = value_136
                value_138 = local_t2p_l771_ef86241590_93._value if not local_t2p_l771_ef86241590_93._state else local_t2p_l771_ef86241590_93.get()
                value_139 = local_t2p_l776_8a3d472d54_136
                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_138, value_139, True)
                value_141 = local_t2p_l775_706758f197_133
                value_142 = value_141
            except _Continue:
                continue
            except _Break:
                break
        value_143 = local_t2p_l761_f1fa3d661f_9
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        return value_144
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_145
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca = False
def fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca(state, local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, local_t2p_l1175_28e549dce9_2, local_t2p_l1176_0132ea759c_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca"
    if not _by_value:
        local_t2p_l1173_1088a66643_0 = local_t2p_l1173_1088a66643_0._value if not local_t2p_l1173_1088a66643_0._state else local_t2p_l1173_1088a66643_0.get()
        local_t2p_l1174_300cd6e339_1 = local_t2p_l1174_300cd6e339_1._value if not local_t2p_l1174_300cd6e339_1._state else local_t2p_l1174_300cd6e339_1.get()
        local_t2p_l1176_0132ea759c_3 = local_t2p_l1176_0132ea759c_3._value if not local_t2p_l1176_0132ea759c_3._state else local_t2p_l1176_0132ea759c_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca, unit_010ddc700f9b, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca = True
    try:
        value_5 = local_t2p_l1176_0132ea759c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1173_1088a66643_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1174_300cd6e339_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1176_0132ea759c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1176_0132ea759c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1176_0132ea759c_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78 = False
def fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78(state, local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1, local_t2p_l1279_3218deda96_2, local_t2p_l1280_d765974cf1_3, local_t2p_l1281_1d37910f04_4, local_t2p_l1282_a3c76ab328_5, local_t2p_l1283_c52587626a_6, local_t2p_l1284_8eb395771a_7, local_t2p_l1285_349f76df3f_8, local_t2p_l1286_6858a65314_9, local_t2p_l1287_6c91ae2312_10, local_t2p_l1288_bb17b16ab2_11, local_t2p_l1289_4acf7b4858_12, local_t2p_l1290_1f4f246d68_13, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78"
    if not _by_value:
        local_t2p_l1277_94638e1996_0 = local_t2p_l1277_94638e1996_0._value if not local_t2p_l1277_94638e1996_0._state else local_t2p_l1277_94638e1996_0.get()
        local_t2p_l1278_68996767a6_1 = local_t2p_l1278_68996767a6_1._value if not local_t2p_l1278_68996767a6_1._state else local_t2p_l1278_68996767a6_1.get()
        local_t2p_l1279_3218deda96_2 = local_t2p_l1279_3218deda96_2._value if not local_t2p_l1279_3218deda96_2._state else local_t2p_l1279_3218deda96_2.get()
        local_t2p_l1280_d765974cf1_3 = local_t2p_l1280_d765974cf1_3._value if not local_t2p_l1280_d765974cf1_3._state else local_t2p_l1280_d765974cf1_3.get()
        local_t2p_l1281_1d37910f04_4 = local_t2p_l1281_1d37910f04_4._value if not local_t2p_l1281_1d37910f04_4._state else local_t2p_l1281_1d37910f04_4.get()
        local_t2p_l1282_a3c76ab328_5 = local_t2p_l1282_a3c76ab328_5._value if not local_t2p_l1282_a3c76ab328_5._state else local_t2p_l1282_a3c76ab328_5.get()
        local_t2p_l1283_c52587626a_6 = local_t2p_l1283_c52587626a_6._value if not local_t2p_l1283_c52587626a_6._state else local_t2p_l1283_c52587626a_6.get()
        local_t2p_l1284_8eb395771a_7 = local_t2p_l1284_8eb395771a_7._value if not local_t2p_l1284_8eb395771a_7._state else local_t2p_l1284_8eb395771a_7.get()
        local_t2p_l1285_349f76df3f_8 = local_t2p_l1285_349f76df3f_8._value if not local_t2p_l1285_349f76df3f_8._state else local_t2p_l1285_349f76df3f_8.get()
        local_t2p_l1286_6858a65314_9 = local_t2p_l1286_6858a65314_9._value if not local_t2p_l1286_6858a65314_9._state else local_t2p_l1286_6858a65314_9.get()
        local_t2p_l1287_6c91ae2312_10 = local_t2p_l1287_6c91ae2312_10._value if not local_t2p_l1287_6c91ae2312_10._state else local_t2p_l1287_6c91ae2312_10.get()
        local_t2p_l1288_bb17b16ab2_11 = local_t2p_l1288_bb17b16ab2_11._value if not local_t2p_l1288_bb17b16ab2_11._state else local_t2p_l1288_bb17b16ab2_11.get()
        local_t2p_l1289_4acf7b4858_12 = local_t2p_l1289_4acf7b4858_12._value if not local_t2p_l1289_4acf7b4858_12._state else local_t2p_l1289_4acf7b4858_12.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78, unit_4029e073410b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78 = True
    try:
        value_15 = local_t2p_l1277_94638e1996_0
        value_16 = local_t2p_l1278_68996767a6_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1279_3218deda96_2
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1280_d765974cf1_3
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l1281_1d37910f04_4
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l1282_a3c76ab328_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1283_c52587626a_6
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l1284_8eb395771a_7
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l1285_349f76df3f_8
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l1286_6858a65314_9
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l1287_6c91ae2312_10
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l1288_bb17b16ab2_11
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l1289_4acf7b4858_12
        value_39 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_38, True)
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24 = False
def fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24(state, local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3, local_t2p_l1888_4a70e2bfc5_4, local_t2p_l1889_15e4a43fb1_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24"
    if not _by_value:
        local_t2p_l1884_e2935acd67_0 = local_t2p_l1884_e2935acd67_0._value if not local_t2p_l1884_e2935acd67_0._state else local_t2p_l1884_e2935acd67_0.get()
        local_t2p_l1885_76ecdb8310_1 = local_t2p_l1885_76ecdb8310_1._value if not local_t2p_l1885_76ecdb8310_1._state else local_t2p_l1885_76ecdb8310_1.get()
        local_t2p_l1886_7ac3c057ab_2 = local_t2p_l1886_7ac3c057ab_2._value if not local_t2p_l1886_7ac3c057ab_2._state else local_t2p_l1886_7ac3c057ab_2.get()
        local_t2p_l1887_e8d24eeff2_3 = local_t2p_l1887_e8d24eeff2_3._value if not local_t2p_l1887_e8d24eeff2_3._state else local_t2p_l1887_e8d24eeff2_3.get()
        local_t2p_l1889_15e4a43fb1_5 = local_t2p_l1889_15e4a43fb1_5._value if not local_t2p_l1889_15e4a43fb1_5._state else local_t2p_l1889_15e4a43fb1_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24 = True
    try:
        value_7 = local_t2p_l1884_e2935acd67_0
        value_8 = local_t2p_l1885_76ecdb8310_1
        value_9 = local_t2p_l1889_15e4a43fb1_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1886_7ac3c057ab_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1887_e8d24eeff2_3
        value_14 = _Cell(value_13)
        value_15 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02 = False
def fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02(state, local_t2p_l2713_4d73d1a0a8_0, local_t2p_l2714_5f09b40455_1, local_t2p_l2715_8533fecfc4_2, local_t2p_l2716_054f26c0c1_3, local_t2p_l2717_54581630c9_4, local_t2p_l2718_f163cd2b53_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02"
    if not _by_value:
        local_t2p_l2713_4d73d1a0a8_0 = local_t2p_l2713_4d73d1a0a8_0._value if not local_t2p_l2713_4d73d1a0a8_0._state else local_t2p_l2713_4d73d1a0a8_0.get()
        local_t2p_l2714_5f09b40455_1 = local_t2p_l2714_5f09b40455_1._value if not local_t2p_l2714_5f09b40455_1._state else local_t2p_l2714_5f09b40455_1.get()
        local_t2p_l2715_8533fecfc4_2 = local_t2p_l2715_8533fecfc4_2._value if not local_t2p_l2715_8533fecfc4_2._state else local_t2p_l2715_8533fecfc4_2.get()
        local_t2p_l2716_054f26c0c1_3 = local_t2p_l2716_054f26c0c1_3._value if not local_t2p_l2716_054f26c0c1_3._state else local_t2p_l2716_054f26c0c1_3.get()
        local_t2p_l2718_f163cd2b53_5 = local_t2p_l2718_f163cd2b53_5._value if not local_t2p_l2718_f163cd2b53_5._state else local_t2p_l2718_f163cd2b53_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02 = True
    try:
        value_7 = local_t2p_l2713_4d73d1a0a8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2714_5f09b40455_1
        value_10 = local_t2p_l2718_f163cd2b53_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2715_8533fecfc4_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2716_054f26c0c1_3
        value_15 = _Cell(value_14)
        value_16 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767 = False
def fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767(state, local_t2p_l2758_f5d91774b8_0, local_t2p_l2759_472d1a6e05_1, local_t2p_l2760_3893f0115c_2, local_t2p_l2761_29827b4a27_3, local_t2p_l2762_59a0f9d829_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767"
    if not _by_value:
        local_t2p_l2758_f5d91774b8_0 = local_t2p_l2758_f5d91774b8_0._value if not local_t2p_l2758_f5d91774b8_0._state else local_t2p_l2758_f5d91774b8_0.get()
        local_t2p_l2759_472d1a6e05_1 = local_t2p_l2759_472d1a6e05_1._value if not local_t2p_l2759_472d1a6e05_1._state else local_t2p_l2759_472d1a6e05_1.get()
        local_t2p_l2760_3893f0115c_2 = local_t2p_l2760_3893f0115c_2._value if not local_t2p_l2760_3893f0115c_2._state else local_t2p_l2760_3893f0115c_2.get()
        local_t2p_l2762_59a0f9d829_4 = local_t2p_l2762_59a0f9d829_4._value if not local_t2p_l2762_59a0f9d829_4._state else local_t2p_l2762_59a0f9d829_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767, unit_51fda80c043a, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767 = True
    try:
        value_6 = local_t2p_l2758_f5d91774b8_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l2762_59a0f9d829_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2759_472d1a6e05_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2760_3893f0115c_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2762_59a0f9d829_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l2762_59a0f9d829_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = local_t2p_l2762_59a0f9d829_4
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
        value_20 = local_t2p_l2762_59a0f9d829_4
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 3.0, True)
        value_22 = local_t2p_l2762_59a0f9d829_4
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 4.0, True)
        value_24 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f(state, value_7, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb = False
def fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb(state, local_t2p_l2839_c79ffa820d_0, local_t2p_l2840_81ff64ef66_1, local_t2p_l2841_db0f8ef34d_2, local_t2p_l2842_8fdfd07cf8_3, local_t2p_l2843_3e13e3fdcc_4, local_t2p_l2844_52f5119ac8_5, local_t2p_l2845_44f7e27253_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb"
    if not _by_value:
        local_t2p_l2840_81ff64ef66_1 = local_t2p_l2840_81ff64ef66_1._value if not local_t2p_l2840_81ff64ef66_1._state else local_t2p_l2840_81ff64ef66_1.get()
        local_t2p_l2844_52f5119ac8_5 = local_t2p_l2844_52f5119ac8_5._value if not local_t2p_l2844_52f5119ac8_5._state else local_t2p_l2844_52f5119ac8_5.get()
        local_t2p_l2845_44f7e27253_6 = local_t2p_l2845_44f7e27253_6._value if not local_t2p_l2845_44f7e27253_6._state else local_t2p_l2845_44f7e27253_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb = True
    try:
        value_8 = local_t2p_l2844_52f5119ac8_5
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "isConnected", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l2840_81ff64ef66_1
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "observer", True)
            local_t2p_l2846_5d05969dbe_16 = value_16
            value_18 = local_t2p_l2846_5d05969dbe_16
            value_19 = "unobserve"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l2847_1a874daf27_21 = value_21
            value_23 = local_t2p_l2846_5d05969dbe_16
            value_24 = local_t2p_l2847_1a874daf27_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l2848_528ff7f745_25 = value_25
            value_27 = local_t2p_l2848_528ff7f745_25
            value_28 = local_t2p_l2846_5d05969dbe_16
            value_29 = local_t2p_l2847_1a874daf27_21
            value_30 = local_t2p_l2844_52f5119ac8_5
            value_31 = _Cell(value_30)
            value_32 = _Vector([value_31], 1)
            local_t2p_l2849_08d6962231_32 = _Cell(value_32)
            value_34 = local_t2p_l2849_08d6962231_32
            value_35 = value_34
            value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_35, True)
            value_37 = value_36
            value_38 = local_t2p_l2840_81ff64ef66_1
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "elementsCache", True)
            local_t2p_l2850_d0c9530586_39 = value_39
            value_41 = local_t2p_l2850_d0c9530586_39
            value_42 = "delete"
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
            local_t2p_l2851_bdb525e834_44 = value_44
            value_46 = local_t2p_l2850_d0c9530586_39
            value_47 = local_t2p_l2851_bdb525e834_44
            value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
            local_t2p_l2852_530140f03a_48 = value_48
            value_50 = local_t2p_l2852_530140f03a_48
            value_51 = local_t2p_l2850_d0c9530586_39
            value_52 = local_t2p_l2851_bdb525e834_44
            value_53 = local_t2p_l2845_44f7e27253_6
            value_54 = _Cell(value_53)
            value_55 = _Vector([value_54], 1)
            local_t2p_l2853_07ca7b0b3b_55 = _Cell(value_55)
            value_57 = local_t2p_l2853_07ca7b0b3b_55
            value_58 = value_57
            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_58, True)
            value_60 = value_59
        else:
            pass
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9(state, local_t2p_l3026_e39d08cf0f_0, local_t2p_l3027_adbab67ac9_1, local_t2p_l3028_59a09373aa_2, local_t2p_l3029_6d57fe5591_3, local_t2p_l3030_d0d8ab9b7d_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9"
    if not _by_value:
        local_t2p_l3027_adbab67ac9_1 = local_t2p_l3027_adbab67ac9_1._value if not local_t2p_l3027_adbab67ac9_1._state else local_t2p_l3027_adbab67ac9_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9 = True
    try:
        value_6 = local_t2p_l3027_adbab67ac9_1
        local_t2p_l3031_e3ebc8b0f0_6 = value_6
        value_8 = local_t2p_l3031_e3ebc8b0f0_6
        value_9 = "getVirtualIndexes"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l3032_3e7ef5a2b5_11 = value_11
        value_13 = local_t2p_l3031_e3ebc8b0f0_6
        value_14 = local_t2p_l3032_3e7ef5a2b5_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l3033_914104506e_15 = value_15
        value_17 = local_t2p_l3033_914104506e_15
        value_18 = local_t2p_l3031_e3ebc8b0f0_6
        value_19 = local_t2p_l3032_3e7ef5a2b5_11
        value_20 = _Vector([], 0)
        local_t2p_l3034_9f4bb6f805_20 = _Cell(value_20)
        value_22 = local_t2p_l3034_9f4bb6f805_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_23, True)
        value_25 = value_24
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l3027_adbab67ac9_1
        local_t2p_l3035_32874fe6b3_27 = value_27
        value_29 = local_t2p_l3035_32874fe6b3_27
        value_30 = "getMeasurements"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l3036_ba51f21126_32 = value_32
        value_34 = local_t2p_l3035_32874fe6b3_27
        value_35 = local_t2p_l3036_ba51f21126_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l3037_3ccd2fb82a_36 = value_36
        value_38 = local_t2p_l3037_3ccd2fb82a_36
        value_39 = local_t2p_l3035_32874fe6b3_27
        value_40 = local_t2p_l3036_ba51f21126_32
        value_41 = _Vector([], 0)
        local_t2p_l3038_c15ea71d55_41 = _Cell(value_41)
        value_43 = local_t2p_l3038_c15ea71d55_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_26, value_47], 2)
        local_t2p_l3039_8ad486381d_48 = _Cell(value_48)
        value_50 = local_t2p_l3039_8ad486381d_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_51, True)
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e = False
def fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e(state, local_t2p_l3124_e78ff10980_0, local_t2p_l3125_a94cffe735_1, local_t2p_l3126_7f01332f94_2, local_t2p_l3127_07d2b2bf3b_3, local_t2p_l3128_288a314170_4, local_t2p_l3129_0def057774_5, local_t2p_l3130_8f4c83a7d4_6, local_t2p_l3131_e1b3bfe0e1_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e"
    if not _by_value:
        local_t2p_l3124_e78ff10980_0 = local_t2p_l3124_e78ff10980_0._value if not local_t2p_l3124_e78ff10980_0._state else local_t2p_l3124_e78ff10980_0.get()
        local_t2p_l3125_a94cffe735_1 = local_t2p_l3125_a94cffe735_1._value if not local_t2p_l3125_a94cffe735_1._state else local_t2p_l3125_a94cffe735_1.get()
        local_t2p_l3126_7f01332f94_2 = local_t2p_l3126_7f01332f94_2._value if not local_t2p_l3126_7f01332f94_2._state else local_t2p_l3126_7f01332f94_2.get()
        local_t2p_l3127_07d2b2bf3b_3 = local_t2p_l3127_07d2b2bf3b_3._value if not local_t2p_l3127_07d2b2bf3b_3._state else local_t2p_l3127_07d2b2bf3b_3.get()
        local_t2p_l3128_288a314170_4 = local_t2p_l3128_288a314170_4._value if not local_t2p_l3128_288a314170_4._state else local_t2p_l3128_288a314170_4.get()
        local_t2p_l3129_0def057774_5 = local_t2p_l3129_0def057774_5._value if not local_t2p_l3129_0def057774_5._state else local_t2p_l3129_0def057774_5.get()
        local_t2p_l3131_e1b3bfe0e1_7 = local_t2p_l3131_e1b3bfe0e1_7._value if not local_t2p_l3131_e1b3bfe0e1_7._state else local_t2p_l3131_e1b3bfe0e1_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e, unit_51fda80c043a, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e = True
    try:
        value_9 = local_t2p_l3124_e78ff10980_0
        value_10 = local_t2p_l3125_a94cffe735_1
        value_11 = local_t2p_l3126_7f01332f94_2
        value_12 = local_t2p_l3127_07d2b2bf3b_3
        value_13 = local_t2p_l3131_e1b3bfe0e1_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3128_288a314170_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3129_0def057774_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3131_e1b3bfe0e1_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3(state, local_t2p_l3194_6a413ece88_0, local_t2p_l3195_833c4616c9_1, local_t2p_l3196_207b7dbd25_2, local_t2p_l3197_f2851362a1_3, local_t2p_l3198_29602ec731_4, local_t2p_l3199_0194c6e4d2_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3"
    if not _by_value:
        local_t2p_l3195_833c4616c9_1 = local_t2p_l3195_833c4616c9_1._value if not local_t2p_l3195_833c4616c9_1._state else local_t2p_l3195_833c4616c9_1.get()
        local_t2p_l3199_0194c6e4d2_5 = local_t2p_l3199_0194c6e4d2_5._value if not local_t2p_l3199_0194c6e4d2_5._state else local_t2p_l3199_0194c6e4d2_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3 = True
    try:
        value_7 = local_t2p_l3199_0194c6e4d2_5
        local_t2p_l3200_6ee2bbf2f7_7 = value_7
        value_9 = local_t2p_l3200_6ee2bbf2f7_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = local_t2p_l3195_833c4616c9_1
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "options", True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "scrollEndThreshold", True)
            value_12 = value_15
        else:
            value_16 = local_t2p_l3200_6ee2bbf2f7_7
            value_12 = value_16
        value_17 = value_12
        local_t2p_l3201_5907389f62_17 = value_17
        value_19 = local_t2p_l3195_833c4616c9_1
        local_t2p_l3202_703f550d76_19 = value_19
        value_21 = local_t2p_l3202_703f550d76_19
        value_22 = "getDistanceFromEnd"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l3203_dc7cdf746b_24 = value_24
        value_26 = local_t2p_l3202_703f550d76_19
        value_27 = local_t2p_l3203_dc7cdf746b_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l3204_6d3c2657b4_28 = value_28
        value_30 = local_t2p_l3204_6d3c2657b4_28
        value_31 = local_t2p_l3202_703f550d76_19
        value_32 = local_t2p_l3203_dc7cdf746b_24
        value_33 = _Vector([], 0)
        local_t2p_l3205_57510d8be1_33 = _Cell(value_33)
        value_35 = local_t2p_l3205_57510d8be1_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_36, True)
        value_38 = value_37
        value_39 = local_t2p_l3201_5907389f62_17
        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_38, value_39, "Le", True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
        return value_42
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6 = False
def fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6(state, local_t2p_l3212_dd6f0d125a_0, local_t2p_l3213_eb12f73439_1, local_t2p_l3214_48984233a4_2, local_t2p_l3215_10d0d0a9c3_3, local_t2p_l3216_bc47124302_4, local_t2p_l3217_77cf40e605_5, local_t2p_l3218_b80922c4e0_6, local_t2p_l3219_aebbd56fb5_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6"
    if not _by_value:
        local_t2p_l3213_eb12f73439_1 = local_t2p_l3213_eb12f73439_1._value if not local_t2p_l3213_eb12f73439_1._state else local_t2p_l3213_eb12f73439_1.get()
        local_t2p_l3219_aebbd56fb5_7 = local_t2p_l3219_aebbd56fb5_7._value if not local_t2p_l3219_aebbd56fb5_7._state else local_t2p_l3219_aebbd56fb5_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6 = True
    try:
        value_9 = local_t2p_l3219_aebbd56fb5_7
        local_t2p_l3220_2dd9b2a8c0_9 = value_9
        value_11 = local_t2p_l3220_2dd9b2a8c0_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = 0.0
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l3220_2dd9b2a8c0_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l3221_3c150a60c9_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "size", False, True)
        local_t2p_l3222_cfa87a9e7e_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scrollOffset", False, True)
        local_t2p_l3223_9d685d90fa_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maxOffset", False, True)
        local_t2p_l3224_f2e56703c3_24 = value_24
        value_26 = local_t2p_l3213_eb12f73439_1
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "scrollElement", True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        value_29 = not (value_28)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = 0.0
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
            return value_34
        else:
            pass
        value_35 = local_t2p_l3222_cfa87a9e7e_20
        value_36 = local_t2p_l3213_eb12f73439_1
        local_t2p_l3225_46a14e70c9_36 = value_36
        value_38 = local_t2p_l3225_46a14e70c9_36
        value_39 = "getSize"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l3226_5037ae6c20_41 = value_41
        value_43 = local_t2p_l3225_46a14e70c9_36
        value_44 = local_t2p_l3226_5037ae6c20_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l3227_038c017f9f_45 = value_45
        value_47 = local_t2p_l3227_038c017f9f_45
        value_48 = local_t2p_l3225_46a14e70c9_36
        value_49 = local_t2p_l3226_5037ae6c20_41
        value_50 = _Vector([], 0)
        local_t2p_l3228_178f1589fd_50 = _Cell(value_50)
        value_52 = local_t2p_l3228_178f1589fd_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_53, True)
        value_55 = value_54
        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_55, True)
        value_57 = local_t2p_l3223_9d685d90fa_22
        value_58 = local_t2p_l3213_eb12f73439_1
        local_t2p_l3229_37f4c55120_58 = value_58
        value_60 = local_t2p_l3229_37f4c55120_58
        value_61 = "getScrollOffset"
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_60, value_62, True)
        local_t2p_l3230_face99d4a9_63 = value_63
        value_65 = local_t2p_l3229_37f4c55120_58
        value_66 = local_t2p_l3230_face99d4a9_63
        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_65, value_66, True)
        local_t2p_l3231_c7aa039632_67 = value_67
        value_69 = local_t2p_l3231_c7aa039632_67
        value_70 = local_t2p_l3229_37f4c55120_58
        value_71 = local_t2p_l3230_face99d4a9_63
        value_72 = _Vector([], 0)
        local_t2p_l3232_9ee610461c_72 = _Cell(value_72)
        value_74 = local_t2p_l3232_9ee610461c_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_69, value_70, value_71, value_75, True)
        value_77 = value_76
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_77, True)
        value_79 = local_t2p_l3218_b80922c4e0_6._value if not local_t2p_l3218_b80922c4e0_6._state else local_t2p_l3218_b80922c4e0_6.get()
        value_80 = "auto"
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
        value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_79, value_81, True)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = local_t2p_l3217_77cf40e605_5._value if not local_t2p_l3217_77cf40e605_5._state else local_t2p_l3217_77cf40e605_5.get()
            value_87 = local_t2p_l3223_9d685d90fa_22
            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
            value_89 = local_t2p_l3222_cfa87a9e7e_20
            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_88, value_90, True)
            value_92 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_86, value_91, "Ge", True)
            value_93 = value_92
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
            value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
            if value_95:
                value_97 = "end"
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                value_96 = value_98
            else:
                value_99 = "start"
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                value_96 = value_100
            local_t2p_l3233_dadc03ec19_100 = value_96
            value_102 = local_t2p_l3233_dadc03ec19_100
            local_t2p_l3218_b80922c4e0_6._value = value_102
            local_t2p_l3218_b80922c4e0_6._state = 0
            value_103 = local_t2p_l3233_dadc03ec19_100
            value_104 = value_103
            value_105 = value_104
        else:
            pass
        value_106 = local_t2p_l3218_b80922c4e0_6._value if not local_t2p_l3218_b80922c4e0_6._state else local_t2p_l3218_b80922c4e0_6.get()
        value_107 = "center"
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
        value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_106, value_108, True)
        value_110 = value_109
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111, True)
        if value_112:
            value_113 = local_t2p_l3217_77cf40e605_5._value if not local_t2p_l3217_77cf40e605_5._state else local_t2p_l3217_77cf40e605_5.get()
            local_t2p_l3234_0d7bef37b3_113 = value_113
            value_115 = local_t2p_l3234_0d7bef37b3_113
            value_116 = local_t2p_l3221_3c150a60c9_18
            value_117 = local_t2p_l3222_cfa87a9e7e_20
            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_116, value_118, True)
            value_120 = 2.0
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
            value_122 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_119, value_121, True)
            value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_115, value_122, True)
            local_t2p_l3235_8ad622198f_123 = value_123
            value_125 = local_t2p_l3235_8ad622198f_123
            local_t2p_l3217_77cf40e605_5._value = value_125
            local_t2p_l3217_77cf40e605_5._state = 0
            value_126 = local_t2p_l3235_8ad622198f_123
            value_127 = value_126
            value_128 = value_127
            value_129 = value_128
        else:
            value_130 = local_t2p_l3218_b80922c4e0_6._value if not local_t2p_l3218_b80922c4e0_6._state else local_t2p_l3218_b80922c4e0_6.get()
            value_131 = "end"
            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
            value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_130, value_132, True)
            value_134 = value_133
            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
            value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
            if value_136:
                value_137 = local_t2p_l3217_77cf40e605_5._value if not local_t2p_l3217_77cf40e605_5._state else local_t2p_l3217_77cf40e605_5.get()
                local_t2p_l3236_51ea311a8c_137 = value_137
                value_139 = local_t2p_l3236_51ea311a8c_137
                value_140 = local_t2p_l3222_cfa87a9e7e_20
                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_139, value_141, True)
                local_t2p_l3237_7843472b51_142 = value_142
                value_144 = local_t2p_l3237_7843472b51_142
                local_t2p_l3217_77cf40e605_5._value = value_144
                local_t2p_l3217_77cf40e605_5._state = 0
                value_145 = local_t2p_l3237_7843472b51_142
                value_146 = value_145
                value_147 = value_146
                value_148 = value_147
            else:
                pass
        value_149 = local_t2p_l3224_f2e56703c3_24
        value_150 = local_t2p_l3213_eb12f73439_1
        local_t2p_l3238_a976f5c348_150 = value_150
        value_152 = local_t2p_l3238_a976f5c348_150
        value_153 = "getMaxScrollOffset"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_152, value_154, True)
        local_t2p_l3239_84e9b8a2b7_155 = value_155
        value_157 = local_t2p_l3238_a976f5c348_150
        value_158 = local_t2p_l3239_84e9b8a2b7_155
        value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_157, value_158, True)
        local_t2p_l3240_5ba4a7421c_159 = value_159
        value_161 = local_t2p_l3240_5ba4a7421c_159
        value_162 = local_t2p_l3238_a976f5c348_150
        value_163 = local_t2p_l3239_84e9b8a2b7_155
        value_164 = _Vector([], 0)
        local_t2p_l3241_7e66dcc557_164 = _Cell(value_164)
        value_166 = local_t2p_l3241_7e66dcc557_164
        value_167 = value_166
        value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_161, value_162, value_163, value_167, True)
        value_169 = value_168
        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_149, value_169, True)
        value_171 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l3242_1bd6788164_171 = value_171
        value_173 = local_t2p_l3242_1bd6788164_171
        value_174 = "max"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_173, value_175, True)
        local_t2p_l3243_a3f2d213e8_176 = value_176
        value_178 = local_t2p_l3242_1bd6788164_171
        value_179 = local_t2p_l3243_a3f2d213e8_176
        value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_178, value_179, True)
        local_t2p_l3244_26532435f3_180 = value_180
        value_182 = local_t2p_l3244_26532435f3_180
        value_183 = local_t2p_l3242_1bd6788164_171
        value_184 = local_t2p_l3243_a3f2d213e8_176
        value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l3245_dbf40dde5a_185 = value_185
        value_187 = local_t2p_l3245_dbf40dde5a_185
        value_188 = "min"
        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
        value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_187, value_189, True)
        local_t2p_l3246_930081bc08_190 = value_190
        value_192 = local_t2p_l3245_dbf40dde5a_185
        value_193 = local_t2p_l3246_930081bc08_190
        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_192, value_193, True)
        local_t2p_l3247_7657c92deb_194 = value_194
        value_196 = local_t2p_l3247_7657c92deb_194
        value_197 = local_t2p_l3245_dbf40dde5a_185
        value_198 = local_t2p_l3246_930081bc08_190
        value_199 = local_t2p_l3224_f2e56703c3_24
        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
        value_201 = _Cell(value_200)
        value_202 = local_t2p_l3217_77cf40e605_5._value if not local_t2p_l3217_77cf40e605_5._state else local_t2p_l3217_77cf40e605_5.get()
        value_203 = _Cell(value_202)
        value_204 = _Vector([value_201, value_203], 2)
        local_t2p_l3248_bc24b03d78_204 = _Cell(value_204)
        value_206 = local_t2p_l3248_bc24b03d78_204
        value_207 = value_206
        value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_196, value_197, value_198, value_207, True)
        value_209 = value_208
        value_210 = _Cell(value_209)
        value_211 = 0.0
        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_211,))
        value_213 = _Cell(value_212)
        value_214 = _Vector([value_210, value_213], 2)
        local_t2p_l3249_def8bdce5f_214 = _Cell(value_214)
        value_216 = local_t2p_l3249_def8bdce5f_214
        value_217 = value_216
        value_218 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_182, value_183, value_184, value_217, True)
        value_219 = value_218
        return value_219
        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_220
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf = False
def fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf(state, local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1, local_t2p_l3505_0ef5cbbeff_2, local_t2p_l3506_929d39f650_3, local_t2p_l3507_bf992c9323_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf"
    if not _by_value:
        local_t2p_l3503_b2e1ac67d3_0 = local_t2p_l3503_b2e1ac67d3_0._value if not local_t2p_l3503_b2e1ac67d3_0._state else local_t2p_l3503_b2e1ac67d3_0.get()
        local_t2p_l3504_3c974b26ad_1 = local_t2p_l3504_3c974b26ad_1._value if not local_t2p_l3504_3c974b26ad_1._state else local_t2p_l3504_3c974b26ad_1.get()
        local_t2p_l3505_0ef5cbbeff_2 = local_t2p_l3505_0ef5cbbeff_2._value if not local_t2p_l3505_0ef5cbbeff_2._state else local_t2p_l3505_0ef5cbbeff_2.get()
        local_t2p_l3507_bf992c9323_4 = local_t2p_l3507_bf992c9323_4._value if not local_t2p_l3507_bf992c9323_4._state else local_t2p_l3507_bf992c9323_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf, unit_4029e073410b, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf = True
    try:
        value_6 = local_t2p_l3503_b2e1ac67d3_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l3507_bf992c9323_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l3504_3c974b26ad_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3505_0ef5cbbeff_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3507_bf992c9323_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353 = False
def fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353(state, local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1, local_t2p_l3664_a724dc8c4a_2, local_t2p_l3665_f8ee80272b_3, local_t2p_l3666_d766a83b77_4, local_t2p_l3667_cfeaf7a61b_5, local_t2p_l3668_17c4249efd_6, local_t2p_l3669_28d9a25999_7, local_t2p_l3670_662bef432c_8, local_t2p_l3671_de64281709_9, local_t2p_l3672_feb43a1c7b_10, local_t2p_l3673_2db817e351_11, local_t2p_l3674_1a2dc82137_12, local_t2p_l3675_fade0ef370_13, local_t2p_l3676_b0de08b962_14, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353"
    if not _by_value:
        local_t2p_l3662_61f7a59b07_0 = local_t2p_l3662_61f7a59b07_0._value if not local_t2p_l3662_61f7a59b07_0._state else local_t2p_l3662_61f7a59b07_0.get()
        local_t2p_l3663_d4fa74798b_1 = local_t2p_l3663_d4fa74798b_1._value if not local_t2p_l3663_d4fa74798b_1._state else local_t2p_l3663_d4fa74798b_1.get()
        local_t2p_l3664_a724dc8c4a_2 = local_t2p_l3664_a724dc8c4a_2._value if not local_t2p_l3664_a724dc8c4a_2._state else local_t2p_l3664_a724dc8c4a_2.get()
        local_t2p_l3665_f8ee80272b_3 = local_t2p_l3665_f8ee80272b_3._value if not local_t2p_l3665_f8ee80272b_3._state else local_t2p_l3665_f8ee80272b_3.get()
        local_t2p_l3667_cfeaf7a61b_5 = local_t2p_l3667_cfeaf7a61b_5._value if not local_t2p_l3667_cfeaf7a61b_5._state else local_t2p_l3667_cfeaf7a61b_5.get()
        local_t2p_l3668_17c4249efd_6 = local_t2p_l3668_17c4249efd_6._value if not local_t2p_l3668_17c4249efd_6._state else local_t2p_l3668_17c4249efd_6.get()
        local_t2p_l3669_28d9a25999_7 = local_t2p_l3669_28d9a25999_7._value if not local_t2p_l3669_28d9a25999_7._state else local_t2p_l3669_28d9a25999_7.get()
        local_t2p_l3670_662bef432c_8 = local_t2p_l3670_662bef432c_8._value if not local_t2p_l3670_662bef432c_8._state else local_t2p_l3670_662bef432c_8.get()
        local_t2p_l3671_de64281709_9 = local_t2p_l3671_de64281709_9._value if not local_t2p_l3671_de64281709_9._state else local_t2p_l3671_de64281709_9.get()
        local_t2p_l3672_feb43a1c7b_10 = local_t2p_l3672_feb43a1c7b_10._value if not local_t2p_l3672_feb43a1c7b_10._state else local_t2p_l3672_feb43a1c7b_10.get()
        local_t2p_l3673_2db817e351_11 = local_t2p_l3673_2db817e351_11._value if not local_t2p_l3673_2db817e351_11._state else local_t2p_l3673_2db817e351_11.get()
        local_t2p_l3674_1a2dc82137_12 = local_t2p_l3674_1a2dc82137_12._value if not local_t2p_l3674_1a2dc82137_12._state else local_t2p_l3674_1a2dc82137_12.get()
        local_t2p_l3675_fade0ef370_13 = local_t2p_l3675_fade0ef370_13._value if not local_t2p_l3675_fade0ef370_13._state else local_t2p_l3675_fade0ef370_13.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353, unit_010ddc700f9b, unit_232313f05355, unit_4029e073410b, unit_408a44ecdc23, unit_4b904c3060f4, unit_4d89f1d7a209, unit_4e31027b0653, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8ce6fe68a7a5, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9e9201baafa1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_aeda36f2ade4, unit_b7330de0a65b, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_e4a160effbf3, unit_e68ed830658d, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353 = True
    try:
        value_16 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3677_cc2af31005_16 = value_16
        value_18 = "unsubs"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        local_t2p_l3678_ef54f503e0_19 = value_19
        value_21 = _Vector([], 0)
        local_t2p_l3679_fe9c90829c_21 = _Cell(value_21)
        value_23 = local_t2p_l3679_fe9c90829c_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_24, True)
        local_t2p_l3680_bf2fc2cf3b_25 = value_25
        value_27 = local_t2p_l3677_cc2af31005_16
        value_28 = local_t2p_l3678_ef54f503e0_19
        value_29 = local_t2p_l3680_bf2fc2cf3b_25
        value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_27, value_28, value_29, True, True)
        value_31 = local_t2p_l3680_bf2fc2cf3b_25
        value_32 = value_31
        value_33 = value_32
        value_34 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3681_bc52da312e_34 = value_34
        value_36 = "scrollElement"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        local_t2p_l3682_8d0b11c933_37 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3683_b82c385235_39 = value_39
        value_41 = local_t2p_l3681_bc52da312e_34
        value_42 = local_t2p_l3682_8d0b11c933_37
        value_43 = local_t2p_l3683_b82c385235_39
        value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_41, value_42, value_43, True, True)
        value_45 = local_t2p_l3683_b82c385235_39
        value_46 = value_45
        value_47 = value_46
        value_48 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3684_4cc038cb64_48 = value_48
        value_50 = "targetWindow"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        local_t2p_l3685_ddfc131af5_51 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3686_d5620d9a93_53 = value_53
        value_55 = local_t2p_l3684_4cc038cb64_48
        value_56 = local_t2p_l3685_ddfc131af5_51
        value_57 = local_t2p_l3686_d5620d9a93_53
        value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_55, value_56, value_57, True, True)
        value_59 = local_t2p_l3686_d5620d9a93_53
        value_60 = value_59
        value_61 = value_60
        value_62 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3687_2ba5ad0a65_62 = value_62
        value_64 = "isScrolling"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        local_t2p_l3688_073cd97c23_65 = value_65
        value_67 = False
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
        local_t2p_l3689_84e1075ce4_68 = value_68
        value_70 = local_t2p_l3687_2ba5ad0a65_62
        value_71 = local_t2p_l3688_073cd97c23_65
        value_72 = local_t2p_l3689_84e1075ce4_68
        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_70, value_71, value_72, True, True)
        value_74 = local_t2p_l3689_84e1075ce4_68
        value_75 = value_74
        value_76 = value_75
        value_77 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3690_f85fe5c0f9_77 = value_77
        value_79 = "scrollState"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        local_t2p_l3691_9acec7227e_80 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3692_0d13699563_82 = value_82
        value_84 = local_t2p_l3690_f85fe5c0f9_77
        value_85 = local_t2p_l3691_9acec7227e_80
        value_86 = local_t2p_l3692_0d13699563_82
        value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_84, value_85, value_86, True, True)
        value_88 = local_t2p_l3692_0d13699563_82
        value_89 = value_88
        value_90 = value_89
        value_91 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3693_7a49d0b60d_91 = value_91
        value_93 = "measurementsCache"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        local_t2p_l3694_e27f55dbb3_94 = value_94
        value_96 = _Vector([], 0)
        local_t2p_l3695_f68f722cfb_96 = _Cell(value_96)
        value_98 = local_t2p_l3695_f68f722cfb_96
        value_99 = value_98
        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_99, True)
        local_t2p_l3696_7c69511e53_100 = value_100
        value_102 = local_t2p_l3693_7a49d0b60d_91
        value_103 = local_t2p_l3694_e27f55dbb3_94
        value_104 = local_t2p_l3696_7c69511e53_100
        value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_102, value_103, value_104, True, True)
        value_106 = local_t2p_l3696_7c69511e53_100
        value_107 = value_106
        value_108 = value_107
        value_109 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3697_0ed6e7213b_109 = value_109
        value_111 = "_flatMeasurements"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        local_t2p_l3698_33bfa3e7a8_112 = value_112
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3699_4656f2df03_114 = value_114
        value_116 = local_t2p_l3697_0ed6e7213b_109
        value_117 = local_t2p_l3698_33bfa3e7a8_112
        value_118 = local_t2p_l3699_4656f2df03_114
        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_116, value_117, value_118, True, True)
        value_120 = local_t2p_l3699_4656f2df03_114
        value_121 = value_120
        value_122 = value_121
        value_123 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3700_01e24e11b6_123 = value_123
        value_125 = "itemSizeCache"
        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
        local_t2p_l3701_cec40bec24_126 = value_126
        value_128 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_129 = _Vector([], 0)
        local_t2p_l3702_87766ec3db_129 = _Cell(value_129)
        value_131 = local_t2p_l3702_87766ec3db_129
        value_132 = value_131
        value_133 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_128, value_132, True)
        local_t2p_l3703_e8ba2872d7_133 = value_133
        value_135 = local_t2p_l3700_01e24e11b6_123
        value_136 = local_t2p_l3701_cec40bec24_126
        value_137 = local_t2p_l3703_e8ba2872d7_133
        value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_135, value_136, value_137, True, True)
        value_139 = local_t2p_l3703_e8ba2872d7_133
        value_140 = value_139
        value_141 = value_140
        value_142 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3704_39d18b219f_142 = value_142
        value_144 = "itemSizeCacheVersion"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        local_t2p_l3705_091cac394d_145 = value_145
        value_147 = 0.0
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
        local_t2p_l3706_1a7809a3b3_148 = value_148
        value_150 = local_t2p_l3704_39d18b219f_142
        value_151 = local_t2p_l3705_091cac394d_145
        value_152 = local_t2p_l3706_1a7809a3b3_148
        value_153 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_150, value_151, value_152, True, True)
        value_154 = local_t2p_l3706_1a7809a3b3_148
        value_155 = value_154
        value_156 = value_155
        value_157 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3707_8e6f85028d_157 = value_157
        value_159 = "laneAssignments"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        local_t2p_l3708_46c61a7bf1_160 = value_160
        value_162 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_163 = _Vector([], 0)
        local_t2p_l3709_2d377a3025_163 = _Cell(value_163)
        value_165 = local_t2p_l3709_2d377a3025_163
        value_166 = value_165
        value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_162, value_166, True)
        local_t2p_l3710_0ba0b3652c_167 = value_167
        value_169 = local_t2p_l3707_8e6f85028d_157
        value_170 = local_t2p_l3708_46c61a7bf1_160
        value_171 = local_t2p_l3710_0ba0b3652c_167
        value_172 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_169, value_170, value_171, True, True)
        value_173 = local_t2p_l3710_0ba0b3652c_167
        value_174 = value_173
        value_175 = value_174
        value_176 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3711_16f2f53b3b_176 = value_176
        value_178 = "pendingMin"
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
        local_t2p_l3712_0de46df8c1_179 = value_179
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3713_0391face23_181 = value_181
        value_183 = local_t2p_l3711_16f2f53b3b_176
        value_184 = local_t2p_l3712_0de46df8c1_179
        value_185 = local_t2p_l3713_0391face23_181
        value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_183, value_184, value_185, True, True)
        value_187 = local_t2p_l3713_0391face23_181
        value_188 = value_187
        value_189 = value_188
        value_190 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3714_5ff7054921_190 = value_190
        value_192 = "prevLanes"
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
        local_t2p_l3715_5d6e6b5bcc_193 = value_193
        value_195 = 0.0
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_195,))
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_198 = value_197
        local_t2p_l3716_368c3678c3_198 = value_198
        value_200 = local_t2p_l3714_5ff7054921_190
        value_201 = local_t2p_l3715_5d6e6b5bcc_193
        value_202 = local_t2p_l3716_368c3678c3_198
        value_203 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_200, value_201, value_202, True, True)
        value_204 = local_t2p_l3716_368c3678c3_198
        value_205 = value_204
        value_206 = value_205
        value_207 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3717_99ae79391c_207 = value_207
        value_209 = "lanesChangedFlag"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        local_t2p_l3718_ae1a8eee94_210 = value_210
        value_212 = False
        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_212,))
        local_t2p_l3719_cfd931711f_213 = value_213
        value_215 = local_t2p_l3717_99ae79391c_207
        value_216 = local_t2p_l3718_ae1a8eee94_210
        value_217 = local_t2p_l3719_cfd931711f_213
        value_218 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_215, value_216, value_217, True, True)
        value_219 = local_t2p_l3719_cfd931711f_213
        value_220 = value_219
        value_221 = value_220
        value_222 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3720_1b1450e5c8_222 = value_222
        value_224 = "lanesSettling"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        local_t2p_l3721_142ef24494_225 = value_225
        value_227 = False
        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_227,))
        local_t2p_l3722_5c14e8ee6e_228 = value_228
        value_230 = local_t2p_l3720_1b1450e5c8_222
        value_231 = local_t2p_l3721_142ef24494_225
        value_232 = local_t2p_l3722_5c14e8ee6e_228
        value_233 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_230, value_231, value_232, True, True)
        value_234 = local_t2p_l3722_5c14e8ee6e_228
        value_235 = value_234
        value_236 = value_235
        value_237 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3723_a1300b7e6f_237 = value_237
        value_239 = "pendingScrollAnchor"
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
        local_t2p_l3724_aeb2fec6c3_240 = value_240
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3725_272d9ce349_242 = value_242
        value_244 = local_t2p_l3723_a1300b7e6f_237
        value_245 = local_t2p_l3724_aeb2fec6c3_240
        value_246 = local_t2p_l3725_272d9ce349_242
        value_247 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_244, value_245, value_246, True, True)
        value_248 = local_t2p_l3725_272d9ce349_242
        value_249 = value_248
        value_250 = value_249
        value_251 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3726_9d3c5b6680_251 = value_251
        value_253 = "scrollRect"
        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_253,))
        local_t2p_l3727_18fc6cadb8_254 = value_254
        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3728_b228c706fa_256 = value_256
        value_258 = local_t2p_l3726_9d3c5b6680_251
        value_259 = local_t2p_l3727_18fc6cadb8_254
        value_260 = local_t2p_l3728_b228c706fa_256
        value_261 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_258, value_259, value_260, True, True)
        value_262 = local_t2p_l3728_b228c706fa_256
        value_263 = value_262
        value_264 = value_263
        value_265 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3729_b204ce5382_265 = value_265
        value_267 = "scrollOffset"
        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
        local_t2p_l3730_b871854fc9_268 = value_268
        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3731_011b67aad9_270 = value_270
        value_272 = local_t2p_l3729_b204ce5382_265
        value_273 = local_t2p_l3730_b871854fc9_268
        value_274 = local_t2p_l3731_011b67aad9_270
        value_275 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_272, value_273, value_274, True, True)
        value_276 = local_t2p_l3731_011b67aad9_270
        value_277 = value_276
        value_278 = value_277
        value_279 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3732_29d3ada82f_279 = value_279
        value_281 = "scrollDirection"
        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
        local_t2p_l3733_df4760552a_282 = value_282
        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3734_8602a8aa4c_284 = value_284
        value_286 = local_t2p_l3732_29d3ada82f_279
        value_287 = local_t2p_l3733_df4760552a_282
        value_288 = local_t2p_l3734_8602a8aa4c_284
        value_289 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_286, value_287, value_288, True, True)
        value_290 = local_t2p_l3734_8602a8aa4c_284
        value_291 = value_290
        value_292 = value_291
        value_293 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3735_bda9da213f_293 = value_293
        value_295 = "scrollAdjustments"
        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
        local_t2p_l3736_a08342eca0_296 = value_296
        value_298 = 0.0
        value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_298,))
        local_t2p_l3737_8aea0ca378_299 = value_299
        value_301 = local_t2p_l3735_bda9da213f_293
        value_302 = local_t2p_l3736_a08342eca0_296
        value_303 = local_t2p_l3737_8aea0ca378_299
        value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_301, value_302, value_303, True, True)
        value_305 = local_t2p_l3737_8aea0ca378_299
        value_306 = value_305
        value_307 = value_306
        value_308 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3738_09766c7fee_308 = value_308
        value_310 = "_iosDeferredAdjustment"
        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
        local_t2p_l3739_5e1d4d5410_311 = value_311
        value_313 = 0.0
        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
        local_t2p_l3740_b6cded8b66_314 = value_314
        value_316 = local_t2p_l3738_09766c7fee_308
        value_317 = local_t2p_l3739_5e1d4d5410_311
        value_318 = local_t2p_l3740_b6cded8b66_314
        value_319 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_316, value_317, value_318, True, True)
        value_320 = local_t2p_l3740_b6cded8b66_314
        value_321 = value_320
        value_322 = value_321
        value_323 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3741_df67fc8892_323 = value_323
        value_325 = "_iosTouching"
        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
        local_t2p_l3742_3b1f60c196_326 = value_326
        value_328 = False
        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_328,))
        local_t2p_l3743_f95a2ebc6f_329 = value_329
        value_331 = local_t2p_l3741_df67fc8892_323
        value_332 = local_t2p_l3742_3b1f60c196_326
        value_333 = local_t2p_l3743_f95a2ebc6f_329
        value_334 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_331, value_332, value_333, True, True)
        value_335 = local_t2p_l3743_f95a2ebc6f_329
        value_336 = value_335
        value_337 = value_336
        value_338 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3744_d36a152cdc_338 = value_338
        value_340 = "_iosJustTouchEnded"
        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
        local_t2p_l3745_742bdf7deb_341 = value_341
        value_343 = False
        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_343,))
        local_t2p_l3746_72f22738e9_344 = value_344
        value_346 = local_t2p_l3744_d36a152cdc_338
        value_347 = local_t2p_l3745_742bdf7deb_341
        value_348 = local_t2p_l3746_72f22738e9_344
        value_349 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_346, value_347, value_348, True, True)
        value_350 = local_t2p_l3746_72f22738e9_344
        value_351 = value_350
        value_352 = value_351
        value_353 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3747_6cc147f393_353 = value_353
        value_355 = "_iosTouchEndTimerId"
        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
        local_t2p_l3748_2ca975e932_356 = value_356
        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3749_ddf729d1cf_358 = value_358
        value_360 = local_t2p_l3747_6cc147f393_353
        value_361 = local_t2p_l3748_2ca975e932_356
        value_362 = local_t2p_l3749_ddf729d1cf_358
        value_363 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_360, value_361, value_362, True, True)
        value_364 = local_t2p_l3749_ddf729d1cf_358
        value_365 = value_364
        value_366 = value_365
        value_367 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3750_ca245db5a2_367 = value_367
        value_369 = "_intendedScrollOffset"
        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
        local_t2p_l3751_d7472ef9a3_370 = value_370
        value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3752_44b396f017_372 = value_372
        value_374 = local_t2p_l3750_ca245db5a2_367
        value_375 = local_t2p_l3751_d7472ef9a3_370
        value_376 = local_t2p_l3752_44b396f017_372
        value_377 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_374, value_375, value_376, True, True)
        value_378 = local_t2p_l3752_44b396f017_372
        value_379 = value_378
        value_380 = value_379
        value_381 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3753_73125dc865_381 = value_381
        value_383 = "elementsCache"
        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
        local_t2p_l3754_1cc061d93d_384 = value_384
        value_386 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_387 = _Vector([], 0)
        local_t2p_l3755_eeeb5850e9_387 = _Cell(value_387)
        value_389 = local_t2p_l3755_eeeb5850e9_387
        value_390 = value_389
        value_391 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_386, value_390, True)
        local_t2p_l3756_84c7eec08c_391 = value_391
        value_393 = local_t2p_l3753_73125dc865_381
        value_394 = local_t2p_l3754_1cc061d93d_384
        value_395 = local_t2p_l3756_84c7eec08c_391
        value_396 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_393, value_394, value_395, True, True)
        value_397 = local_t2p_l3756_84c7eec08c_391
        value_398 = value_397
        value_399 = value_398
        value_400 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3757_2a1483c944_400 = value_400
        value_402 = "now"
        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
        local_t2p_l3758_ab56c9a8a7_403 = value_403
        value_405 = local_t2p_l3662_61f7a59b07_0
        value_406 = _Cell(value_405)
        value_407 = local_t2p_l3674_1a2dc82137_12
        value_408 = _Cell(value_407)
        def value_409(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_410 = capture0._value if not capture0._state else capture0.get()
                value_411 = _Cell(value_410)
                value_412 = capture1._value if not capture1._state else capture1.get()
                value_413 = _storage._copy_e18b50ad06c684(value_412, True)
                value_414 = _Cell(value_413)
                return value_409(value_411, value_414)
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc), (state, capture0, capture1,))
        value_415 = value_409(value_406, value_408)
        value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{var _a,_b,_c;return((_c=(_b=(_a=this.targetWindow)==null?void 0:_a.performance)==null?void 0:_b.now)==null?void 0:_c.call(_b))??Date.now()}", False, True, value_415, True)
        local_t2p_l3759_f5007a57a2_416 = value_416
        value_418 = local_t2p_l3757_2a1483c944_400
        value_419 = local_t2p_l3758_ab56c9a8a7_403
        value_420 = local_t2p_l3759_f5007a57a2_416
        value_421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_418, value_419, value_420, True, True)
        value_422 = local_t2p_l3759_f5007a57a2_416
        value_423 = value_422
        value_424 = value_423
        value_425 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3760_4c1e7364e8_425 = value_425
        value_427 = "observer"
        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
        local_t2p_l3761_411e1eb87f_428 = value_428
        value_430 = local_t2p_l3662_61f7a59b07_0
        value_431 = _Cell(value_430)
        value_432 = local_t2p_l3674_1a2dc82137_12
        value_433 = _Cell(value_432)
        def value_434(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_435 = capture0._value if not capture0._state else capture0.get()
                value_436 = _Cell(value_435)
                value_437 = capture1._value if not capture1._state else capture1.get()
                value_438 = _storage._copy_e18b50ad06c684(value_437, True)
                value_439 = _Cell(value_438)
                return value_434(value_436, value_439)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac), (state, capture0, capture1,))
        value_440 = value_434(value_431, value_433)
        value_441 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{let _ro=null;const get=()=>{if(_ro)return _ro;if(!this.targetWindow||!this.targetWindow.ResizeObserver)return null;return _ro=new this.targetWindow.ResizeObserver(entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})})};return{disconnect:()=>{var _a;(_a=get())==null||_a.disconnect();_ro=null},observe:target=>{var _a;return(_a=get())==null?void 0:_a.observe(target,{box:`border-box`})},unobserve:target=>{var _a;return(_a=get())==null?void 0:_a.unobserve(target)}}}", False, True, value_440, True)
        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_443 = _Vector([], 0)
        local_t2p_l3762_ab3a624ebd_443 = _Cell(value_443)
        value_445 = local_t2p_l3762_ab3a624ebd_443
        value_446 = value_445
        value_447 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_441, value_442, value_446, "", False, True)
        local_t2p_l3763_1a13a39a73_447 = value_447
        value_449 = local_t2p_l3760_4c1e7364e8_425
        value_450 = local_t2p_l3761_411e1eb87f_428
        value_451 = local_t2p_l3763_1a13a39a73_447
        value_452 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_449, value_450, value_451, True, True)
        value_453 = local_t2p_l3763_1a13a39a73_447
        value_454 = value_453
        value_455 = value_454
        value_456 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3764_7c9ce907e3_456 = value_456
        value_458 = "range"
        value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
        local_t2p_l3765_b28ac7dcf4_459 = value_459
        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3766_2c9d3d8f82_461 = value_461
        value_463 = local_t2p_l3764_7c9ce907e3_456
        value_464 = local_t2p_l3765_b28ac7dcf4_459
        value_465 = local_t2p_l3766_2c9d3d8f82_461
        value_466 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_463, value_464, value_465, True, True)
        value_467 = local_t2p_l3766_2c9d3d8f82_461
        value_468 = value_467
        value_469 = value_468
        value_470 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3767_b7d83a01b8_470 = value_470
        value_472 = "setOptions"
        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_472,))
        local_t2p_l3768_6715e27a3d_473 = value_473
        value_475 = local_t2p_l3662_61f7a59b07_0
        value_476 = _Cell(value_475)
        value_477 = local_t2p_l3674_1a2dc82137_12
        value_478 = _Cell(value_477)
        value_479 = local_t2p_l3668_17c4249efd_6
        value_480 = _Cell(value_479)
        value_481 = local_t2p_l3669_28d9a25999_7
        value_482 = _Cell(value_481)
        value_483 = local_t2p_l3671_de64281709_9
        value_484 = _Cell(value_483)
        def value_485(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_486 = capture0._value if not capture0._state else capture0.get()
                value_487 = _Cell(value_486)
                value_488 = capture1._value if not capture1._state else capture1.get()
                value_489 = _storage._copy_e18b50ad06c684(value_488, True)
                value_490 = _Cell(value_489)
                value_491 = capture2._value if not capture2._state else capture2.get()
                value_492 = _Cell(value_491)
                value_493 = capture3._value if not capture3._state else capture3.get()
                value_494 = _Cell(value_493)
                value_495 = capture4._value if not capture4._state else capture4.get()
                value_496 = _Cell(value_495)
                return value_485(value_487, value_490, value_492, value_494, value_496)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e), (state, capture0, capture1, capture2, capture3, capture4,))
        value_497 = value_485(value_476, value_478, value_480, value_482, value_484)
        value_498 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "opts2=>{var _a,_b;const merged={debug:false,initialOffset:0,overscan:1,paddingStart:0,paddingEnd:0,scrollPaddingStart:0,scrollPaddingEnd:0,horizontal:false,getItemKey:defaultKeyExtractor,rangeExtractor:defaultRangeExtractor,onChange:()=>{},measureElement,initialRect:{width:0,height:0},scrollMargin:0,gap:0,indexAttribute:`data-index`,initialMeasurementsCache:[],lanes:1,anchorTo:`start`,followOnAppend:false,scrollEndThreshold:1,isScrollingResetDelay:150,enabled:true,isRtl:false,useScrollendEvent:false,useAnimationFrameWithResizeObserver:false,laneAssignmentMode:`estimate`,useCachedMeasurements:false};for(const key in opts2){const v=opts2[key];if(v!==void 0)merged[key]=v}const prevOptions=this.options;let anchor=null;let followOnAppend=null;let edgeKeysChanged=false;if(prevOptions!==void 0&&prevOptions.enabled&&merged.enabled&&merged.anchorTo===`end`&&this.scrollElement!==null){const prevCount=prevOptions.count;const nextCount=merged.count;const measurements=this.getMeasurements();const prevFirstKey=prevCount>0?((_a=measurements[0])==null?void 0:_a.key)??prevOptions.getItemKey(0):null;const prevLastKey=prevCount>0?((_b=measurements[prevCount-1])==null?void 0:_b.key)??prevOptions.getItemKey(prevCount-1):null;if(nextCount!==prevCount||prevCount>0&&nextCount>0&&(merged.getItemKey(0)!==prevFirstKey||merged.getItemKey(nextCount-1)!==prevLastKey)){edgeKeysChanged=true;const item=prevCount>0?this.getVirtualItemForOffset(this.getScrollOffset())??measurements[0]:null;if(item)anchor=[item.key,this.getScrollOffset()-item.start];const behavior=merged.followOnAppend===true?`auto`:merged.followOnAppend||null;if(behavior&&nextCount>prevCount&&this.isAtEnd(prevOptions.scrollEndThreshold)&&(prevCount===0||merged.getItemKey(nextCount-1)!==prevLastKey))followOnAppend=behavior}}this.options=merged;if(edgeKeysChanged){this.pendingMin=0;this.itemSizeCacheVersion++}let anchorResolved=false;let anchorDelta=0;if(anchor&&this.scrollOffset!==null){const[anchorKey,anchorOffset]=anchor;const newMeasurements=this.getMeasurements();const{count,getItemKey}=this.options;let idx=0;while(idx<count&&getItemKey(idx)!==anchorKey)idx++;if(idx<count){const anchorItem=newMeasurements[idx];if(anchorItem){const newOffset=Math.max(0,anchorItem.start+anchorOffset);if(newOffset!==this.scrollOffset){anchorDelta=newOffset-this.scrollOffset;this.scrollOffset=newOffset;anchorResolved=true}}}}if(anchorResolved||followOnAppend)this.pendingScrollAnchor=[anchorResolved?anchor[0]:null,anchorResolved?anchor[1]:0,followOnAppend,anchorDelta]}", False, True, value_497, True)
        local_t2p_l3769_6b22329368_498 = value_498
        value_500 = local_t2p_l3767_b7d83a01b8_470
        value_501 = local_t2p_l3768_6715e27a3d_473
        value_502 = local_t2p_l3769_6b22329368_498
        value_503 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_500, value_501, value_502, True, True)
        value_504 = local_t2p_l3769_6b22329368_498
        value_505 = value_504
        value_506 = value_505
        value_507 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3770_548f13b218_507 = value_507
        value_509 = "notify"
        value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_509,))
        local_t2p_l3771_11c297e8ba_510 = value_510
        value_512 = local_t2p_l3662_61f7a59b07_0
        value_513 = _Cell(value_512)
        value_514 = local_t2p_l3674_1a2dc82137_12
        value_515 = _Cell(value_514)
        def value_516(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_517 = capture0._value if not capture0._state else capture0.get()
                value_518 = _Cell(value_517)
                value_519 = capture1._value if not capture1._state else capture1.get()
                value_520 = _storage._copy_e18b50ad06c684(value_519, True)
                value_521 = _Cell(value_520)
                return value_516(value_518, value_521)
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00), (state, capture0, capture1,))
        value_522 = value_516(value_513, value_515)
        value_523 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "sync=>{var _a,_b;(_b=(_a=this.options).onChange)==null||_b.call(_a,this,sync)}", False, True, value_522, True)
        local_t2p_l3772_b90f084d91_523 = value_523
        value_525 = local_t2p_l3770_548f13b218_507
        value_526 = local_t2p_l3771_11c297e8ba_510
        value_527 = local_t2p_l3772_b90f084d91_523
        value_528 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_525, value_526, value_527, True, True)
        value_529 = local_t2p_l3772_b90f084d91_523
        value_530 = value_529
        value_531 = value_530
        value_532 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3773_fc636313f6_532 = value_532
        value_534 = "maybeNotify"
        value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
        local_t2p_l3774_ac82cef098_535 = value_535
        value_537 = local_t2p_l3664_a724dc8c4a_2
        value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537, True)
        value_539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_540 = local_t2p_l3662_61f7a59b07_0
        value_541 = _Cell(value_540)
        value_542 = local_t2p_l3674_1a2dc82137_12
        value_543 = _Cell(value_542)
        def value_544(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_545 = capture0._value if not capture0._state else capture0.get()
                value_546 = _Cell(value_545)
                value_547 = capture1._value if not capture1._state else capture1.get()
                value_548 = _storage._copy_e18b50ad06c684(value_547, True)
                value_549 = _Cell(value_548)
                return value_544(value_546, value_549)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437), (state, capture0, capture1,))
        value_550 = value_544(value_541, value_543)
        value_551 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this.calculateRange();return[this.isScrolling,this.range?this.range.startIndex:null,this.range?this.range.endIndex:null]}", False, True, value_550, True)
        value_552 = _Cell(value_551)
        value_553 = local_t2p_l3662_61f7a59b07_0
        value_554 = _Cell(value_553)
        value_555 = local_t2p_l3674_1a2dc82137_12
        value_556 = _Cell(value_555)
        def value_557(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_558 = capture0._value if not capture0._state else capture0.get()
                value_559 = _Cell(value_558)
                value_560 = capture1._value if not capture1._state else capture1.get()
                value_561 = _storage._copy_e18b50ad06c684(value_560, True)
                value_562 = _Cell(value_561)
                return value_557(value_559, value_562)
            return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304), (state, capture0, capture1,))
        value_563 = value_557(value_554, value_556)
        value_564 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "isScrolling=>{this.notify(isScrolling)}", False, True, value_563, True)
        value_565 = _Cell(value_564)
        value_566 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3775_909d47695d_566 = value_566
        value_568 = local_t2p_l3775_909d47695d_566
        value_569 = False
        value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_569,))
        value_571 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_568, "key", value_570, True)
        value_572 = local_t2p_l3775_909d47695d_566
        value_573 = local_t2p_l3662_61f7a59b07_0
        value_574 = _Cell(value_573)
        value_575 = local_t2p_l3674_1a2dc82137_12
        value_576 = _Cell(value_575)
        def value_577(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_578 = capture0._value if not capture0._state else capture0.get()
                value_579 = _Cell(value_578)
                value_580 = capture1._value if not capture1._state else capture1.get()
                value_581 = _storage._copy_e18b50ad06c684(value_580, True)
                value_582 = _Cell(value_581)
                return value_577(value_579, value_582)
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32), (state, capture0, capture1,))
        value_583 = value_577(value_574, value_576)
        value_584 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debug", 0.0, "()=>this.options.debug", False, True, value_583, True)
        value_585 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_572, "debug", value_584, True)
        value_586 = local_t2p_l3775_909d47695d_566
        value_587 = local_t2p_l3674_1a2dc82137_12
        value_588 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_587, "isScrolling", True)
        value_589 = _Cell(value_588)
        value_590 = local_t2p_l3674_1a2dc82137_12
        value_591 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_590, "range", True)
        value_592 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_591, True)
        if value_592:
            value_594 = local_t2p_l3674_1a2dc82137_12
            value_595 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_594, "range", True)
            value_596 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_595, "startIndex", True)
            value_593 = value_596
        else:
            value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_593 = value_597
        value_598 = _Cell(value_593)
        value_599 = local_t2p_l3674_1a2dc82137_12
        value_600 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_599, "range", True)
        value_601 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_600, True)
        if value_601:
            value_603 = local_t2p_l3674_1a2dc82137_12
            value_604 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_603, "range", True)
            value_605 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_604, "endIndex", True)
            value_602 = value_605
        else:
            value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_602 = value_606
        value_607 = _Cell(value_602)
        value_608 = _Vector([value_589, value_598, value_607], 3)
        local_t2p_l3776_49ac1997a0_608 = _Cell(value_608)
        value_610 = local_t2p_l3776_49ac1997a0_608
        value_611 = value_610
        value_612 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_611, True)
        value_613 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_586, "initialDeps", value_612, True)
        value_614 = local_t2p_l3775_909d47695d_566
        value_615 = value_614
        value_616 = _Cell(value_615)
        value_617 = _Vector([value_552, value_565, value_616], 3)
        local_t2p_l3777_250be2a6d6_617 = _Cell(value_617)
        value_619 = local_t2p_l3777_250be2a6d6_617
        value_620 = value_619
        value_621 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_538, value_539, value_620, "memo", True, True)
        local_t2p_l3778_e8c49bfea9_621 = value_621
        value_623 = local_t2p_l3773_fc636313f6_532
        value_624 = local_t2p_l3774_ac82cef098_535
        value_625 = local_t2p_l3778_e8c49bfea9_621
        value_626 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_623, value_624, value_625, True, True)
        value_627 = local_t2p_l3778_e8c49bfea9_621
        value_628 = value_627
        value_629 = value_628
        value_630 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3779_0a050c21c5_630 = value_630
        value_632 = "cleanup"
        value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_632,))
        local_t2p_l3780_3fe2713f17_633 = value_633
        value_635 = local_t2p_l3662_61f7a59b07_0
        value_636 = _Cell(value_635)
        value_637 = local_t2p_l3674_1a2dc82137_12
        value_638 = _Cell(value_637)
        def value_639(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_640 = capture0._value if not capture0._state else capture0.get()
                value_641 = _Cell(value_640)
                value_642 = capture1._value if not capture1._state else capture1.get()
                value_643 = _storage._copy_e18b50ad06c684(value_642, True)
                value_644 = _Cell(value_643)
                return value_639(value_641, value_644)
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24), (state, capture0, capture1,))
        value_645 = value_639(value_636, value_638)
        value_646 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this.unsubs.filter(Boolean).forEach(d=>d());this.unsubs=[];this.observer.disconnect();if(this.rafId!=null&&this.targetWindow){this.targetWindow.cancelAnimationFrame(this.rafId);this.rafId=null}this.scrollState=null;this.isScrolling=false;this.scrollDirection=null;this._iosDeferredAdjustment=0;this._iosTouching=false;this._iosJustTouchEnded=false;this.scrollElement=null;this.targetWindow=null}", False, True, value_645, True)
        local_t2p_l3781_56a85caff1_646 = value_646
        value_648 = local_t2p_l3779_0a050c21c5_630
        value_649 = local_t2p_l3780_3fe2713f17_633
        value_650 = local_t2p_l3781_56a85caff1_646
        value_651 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_648, value_649, value_650, True, True)
        value_652 = local_t2p_l3781_56a85caff1_646
        value_653 = value_652
        value_654 = value_653
        value_655 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3782_bfb2a0bdec_655 = value_655
        value_657 = "_didMount"
        value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_657,))
        local_t2p_l3783_426498d3d6_658 = value_658
        value_660 = local_t2p_l3662_61f7a59b07_0
        value_661 = _Cell(value_660)
        value_662 = local_t2p_l3674_1a2dc82137_12
        value_663 = _Cell(value_662)
        def value_664(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_665 = capture0._value if not capture0._state else capture0.get()
                value_666 = _Cell(value_665)
                value_667 = capture1._value if not capture1._state else capture1.get()
                value_668 = _storage._copy_e18b50ad06c684(value_667, True)
                value_669 = _Cell(value_668)
                return value_664(value_666, value_669)
            return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a), (state, capture0, capture1,))
        value_670 = value_664(value_661, value_663)
        value_671 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{return()=>{this.cleanup()}}", False, True, value_670, True)
        local_t2p_l3784_56de542c2e_671 = value_671
        value_673 = local_t2p_l3782_bfb2a0bdec_655
        value_674 = local_t2p_l3783_426498d3d6_658
        value_675 = local_t2p_l3784_56de542c2e_671
        value_676 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_673, value_674, value_675, True, True)
        value_677 = local_t2p_l3784_56de542c2e_671
        value_678 = value_677
        value_679 = value_678
        value_680 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3785_abce7e9b55_680 = value_680
        value_682 = "_willUpdate"
        value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_682,))
        local_t2p_l3786_8e961de0fb_683 = value_683
        value_685 = local_t2p_l3662_61f7a59b07_0
        value_686 = _Cell(value_685)
        value_687 = local_t2p_l3674_1a2dc82137_12
        value_688 = _Cell(value_687)
        value_689 = local_t2p_l3667_cfeaf7a61b_5
        value_690 = _Cell(value_689)
        value_691 = local_t2p_l3670_662bef432c_8
        value_692 = _Cell(value_691)
        def value_693(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_694 = capture0._value if not capture0._state else capture0.get()
                value_695 = _Cell(value_694)
                value_696 = capture1._value if not capture1._state else capture1.get()
                value_697 = _storage._copy_e18b50ad06c684(value_696, True)
                value_698 = _Cell(value_697)
                value_699 = capture2._value if not capture2._state else capture2.get()
                value_700 = _Cell(value_699)
                value_701 = capture3._value if not capture3._state else capture3.get()
                value_702 = _Cell(value_701)
                return value_693(value_695, value_698, value_700, value_702)
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1), (state, capture0, capture1, capture2, capture3,))
        value_703 = value_693(value_686, value_688, value_690, value_692)
        value_704 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{var _a;const scrollElement=this.options.enabled?this.options.getScrollElement():null;if(this.scrollElement!==scrollElement){this.cleanup();if(!scrollElement){this.maybeNotify();return}this.scrollElement=scrollElement;if(this.scrollElement&&`ownerDocument`in this.scrollElement)this.targetWindow=this.scrollElement.ownerDocument.defaultView;else this.targetWindow=((_a=this.scrollElement)==null?void 0:_a.window)??null;this.elementsCache.forEach(cached=>{this.observer.observe(cached)});this.unsubs.push(this.options.observeElementRect(this,rect=>{this.scrollRect=rect;this.maybeNotify()}));this.unsubs.push(this.options.observeElementOffset(this,(offset,isScrolling)=>{if(isScrolling&&this._intendedScrollOffset===null&&offset===this.scrollOffset)return;if(this._intendedScrollOffset!==null&&Math.abs(offset-this._intendedScrollOffset)<1.5)offset=this._intendedScrollOffset;this._intendedScrollOffset=null;this.scrollAdjustments=0;const prevOffset=this.getScrollOffset();this.scrollDirection=isScrolling?prevOffset===offset?this.scrollDirection:prevOffset<offset?`forward`:`backward`:null;this.scrollOffset=offset;this.isScrolling=isScrolling;this._flushIosDeferredIfReady();if(this.scrollState)this.scheduleScrollReconcile();this.maybeNotify()}));if(`addEventListener`in this.scrollElement){const scrollEl=this.scrollElement;const onTouchStart=()=>{this._iosTouching=true;this._iosJustTouchEnded=false;if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}};const onTouchEnd=()=>{this._iosTouching=false;if(!isIOSWebKit()||this.targetWindow==null)return;this._iosJustTouchEnded=true;this._iosTouchEndTimerId=this.targetWindow.setTimeout(()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()},150)};scrollEl.addEventListener(`touchstart`,onTouchStart,addEventListenerOptions);scrollEl.addEventListener(`touchend`,onTouchEnd,addEventListenerOptions);this.unsubs.push(()=>{scrollEl.removeEventListener(`touchstart`,onTouchStart);scrollEl.removeEventListener(`touchend`,onTouchEnd);if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}})}this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0})}const anchor=this.pendingScrollAnchor;this.pendingScrollAnchor=null;if(anchor&&this.scrollElement&&this.options.enabled){const[key,_offset,followOnAppend,anchorDelta]=anchor;if(key!==null&&!followOnAppend)if(isIOSWebKit()&&(this.isScrolling||this._iosTouching||this._iosJustTouchEnded)){if(anchorDelta!==0)this._iosDeferredAdjustment+=anchorDelta}else this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0});if(followOnAppend)this.scrollToEnd({behavior:followOnAppend})}}", False, True, value_703, True)
        local_t2p_l3787_c7d69650d6_704 = value_704
        value_706 = local_t2p_l3785_abce7e9b55_680
        value_707 = local_t2p_l3786_8e961de0fb_683
        value_708 = local_t2p_l3787_c7d69650d6_704
        value_709 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_706, value_707, value_708, True, True)
        value_710 = local_t2p_l3787_c7d69650d6_704
        value_711 = value_710
        value_712 = value_711
        value_713 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3788_5e914b8f23_713 = value_713
        value_715 = "_flushIosDeferredIfReady"
        value_716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_715,))
        local_t2p_l3789_f969c2b7ad_716 = value_716
        value_718 = local_t2p_l3662_61f7a59b07_0
        value_719 = _Cell(value_718)
        value_720 = local_t2p_l3674_1a2dc82137_12
        value_721 = _Cell(value_720)
        def value_722(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_723 = capture0._value if not capture0._state else capture0.get()
                value_724 = _Cell(value_723)
                value_725 = capture1._value if not capture1._state else capture1.get()
                value_726 = _storage._copy_e18b50ad06c684(value_725, True)
                value_727 = _Cell(value_726)
                return value_722(value_724, value_727)
            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29), (state, capture0, capture1,))
        value_728 = value_722(value_719, value_721)
        value_729 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{if(this._iosDeferredAdjustment===0)return;if(this.isScrolling)return;if(this._iosTouching)return;if(this._iosJustTouchEnded)return;const cur=this.getScrollOffset();const max=this.getMaxScrollOffset();if(cur<0||cur>max)return;if(this._iosDeferredAdjustment<0&&cur>=max-1){this._iosDeferredAdjustment=0;return}const delta=this._iosDeferredAdjustment;this._iosDeferredAdjustment=0;this._scrollToOffset(cur,{adjustments:this.scrollAdjustments+=delta,behavior:void 0})}", False, True, value_728, True)
        local_t2p_l3790_1a03352664_729 = value_729
        value_731 = local_t2p_l3788_5e914b8f23_713
        value_732 = local_t2p_l3789_f969c2b7ad_716
        value_733 = local_t2p_l3790_1a03352664_729
        value_734 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_731, value_732, value_733, True, True)
        value_735 = local_t2p_l3790_1a03352664_729
        value_736 = value_735
        value_737 = value_736
        value_738 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3791_6fcf2a2e7b_738 = value_738
        value_740 = "rafId"
        value_741 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_740,))
        local_t2p_l3792_c3f9b5b158_741 = value_741
        value_743 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l3793_cb784304fb_743 = value_743
        value_745 = local_t2p_l3791_6fcf2a2e7b_738
        value_746 = local_t2p_l3792_c3f9b5b158_741
        value_747 = local_t2p_l3793_cb784304fb_743
        value_748 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_745, value_746, value_747, True, True)
        value_749 = local_t2p_l3793_cb784304fb_743
        value_750 = value_749
        value_751 = value_750
        value_752 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3794_19e1c60935_752 = value_752
        value_754 = "getSize"
        value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_754,))
        local_t2p_l3795_7f03476849_755 = value_755
        value_757 = local_t2p_l3662_61f7a59b07_0
        value_758 = _Cell(value_757)
        value_759 = local_t2p_l3674_1a2dc82137_12
        value_760 = _Cell(value_759)
        def value_761(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_762 = capture0._value if not capture0._state else capture0.get()
                value_763 = _Cell(value_762)
                value_764 = capture1._value if not capture1._state else capture1.get()
                value_765 = _storage._copy_e18b50ad06c684(value_764, True)
                value_766 = _Cell(value_765)
                return value_761(value_763, value_766)
            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704), (state, capture0, capture1,))
        value_767 = value_761(value_758, value_760)
        value_768 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{if(!this.options.enabled){this.scrollRect=null;return 0}this.scrollRect=this.scrollRect??this.options.initialRect;return this.scrollRect[this.options.horizontal?`width`:`height`]}", False, True, value_767, True)
        local_t2p_l3796_51a91ac0ee_768 = value_768
        value_770 = local_t2p_l3794_19e1c60935_752
        value_771 = local_t2p_l3795_7f03476849_755
        value_772 = local_t2p_l3796_51a91ac0ee_768
        value_773 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_770, value_771, value_772, True, True)
        value_774 = local_t2p_l3796_51a91ac0ee_768
        value_775 = value_774
        value_776 = value_775
        value_777 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3797_23bbb3c59a_777 = value_777
        value_779 = "getScrollOffset"
        value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_779,))
        local_t2p_l3798_be457ca50d_780 = value_780
        value_782 = local_t2p_l3662_61f7a59b07_0
        value_783 = _Cell(value_782)
        value_784 = local_t2p_l3674_1a2dc82137_12
        value_785 = _Cell(value_784)
        def value_786(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_787 = capture0._value if not capture0._state else capture0.get()
                value_788 = _Cell(value_787)
                value_789 = capture1._value if not capture1._state else capture1.get()
                value_790 = _storage._copy_e18b50ad06c684(value_789, True)
                value_791 = _Cell(value_790)
                return value_786(value_788, value_791)
            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b), (state, capture0, capture1,))
        value_792 = value_786(value_783, value_785)
        value_793 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{if(!this.options.enabled){this.scrollOffset=null;return 0}this.scrollOffset=this.scrollOffset??(typeof this.options.initialOffset===`function`?this.options.initialOffset():this.options.initialOffset);return this.scrollOffset}", False, True, value_792, True)
        local_t2p_l3799_11c504223d_793 = value_793
        value_795 = local_t2p_l3797_23bbb3c59a_777
        value_796 = local_t2p_l3798_be457ca50d_780
        value_797 = local_t2p_l3799_11c504223d_793
        value_798 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_795, value_796, value_797, True, True)
        value_799 = local_t2p_l3799_11c504223d_793
        value_800 = value_799
        value_801 = value_800
        value_802 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3800_3cfd08c112_802 = value_802
        value_804 = "getMeasurementOptions"
        value_805 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_804,))
        local_t2p_l3801_67aa01617e_805 = value_805
        value_807 = local_t2p_l3664_a724dc8c4a_2
        value_808 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_807, True)
        value_809 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_810 = local_t2p_l3662_61f7a59b07_0
        value_811 = _Cell(value_810)
        value_812 = local_t2p_l3674_1a2dc82137_12
        value_813 = _Cell(value_812)
        def value_814(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_815 = capture0._value if not capture0._state else capture0.get()
                value_816 = _Cell(value_815)
                value_817 = capture1._value if not capture1._state else capture1.get()
                value_818 = _storage._copy_e18b50ad06c684(value_817, True)
                value_819 = _Cell(value_818)
                return value_814(value_816, value_819)
            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de), (state, capture0, capture1,))
        value_820 = value_814(value_811, value_813)
        value_821 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>[this.options.count,this.options.paddingStart,this.options.scrollMargin,this.options.getItemKey,this.options.enabled,this.options.lanes,this.options.laneAssignmentMode,this.options.gap]", False, True, value_820, True)
        value_822 = _Cell(value_821)
        value_823 = local_t2p_l3662_61f7a59b07_0
        value_824 = _Cell(value_823)
        value_825 = local_t2p_l3674_1a2dc82137_12
        value_826 = _Cell(value_825)
        def value_827(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_15295___6914947b87(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_828 = capture0._value if not capture0._state else capture0.get()
                value_829 = _Cell(value_828)
                value_830 = capture1._value if not capture1._state else capture1.get()
                value_831 = _storage._copy_e18b50ad06c684(value_830, True)
                value_832 = _Cell(value_831)
                return value_827(value_829, value_832)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_15295___6914947b87, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_15295___6914947b87), (state, capture0, capture1,))
        value_833 = value_827(value_824, value_826)
        value_834 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 8.0, "(count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap)=>{if(this.prevLanes!==void 0&&this.prevLanes!==lanes)this.lanesChangedFlag=true;this.prevLanes=lanes;this.pendingMin=null;return{count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap}}", False, True, value_833, True)
        value_835 = _Cell(value_834)
        value_836 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3802_9a035e759e_836 = value_836
        value_838 = local_t2p_l3802_9a035e759e_836
        value_839 = False
        value_840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_839,))
        value_841 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_838, "key", value_840, True)
        value_842 = local_t2p_l3802_9a035e759e_836
        value_843 = value_842
        value_844 = _Cell(value_843)
        value_845 = _Vector([value_822, value_835, value_844], 3)
        local_t2p_l3803_409e33991c_845 = _Cell(value_845)
        value_847 = local_t2p_l3803_409e33991c_845
        value_848 = value_847
        value_849 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_808, value_809, value_848, "memo", True, True)
        local_t2p_l3804_9fb21ab27d_849 = value_849
        value_851 = local_t2p_l3800_3cfd08c112_802
        value_852 = local_t2p_l3801_67aa01617e_805
        value_853 = local_t2p_l3804_9fb21ab27d_849
        value_854 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_851, value_852, value_853, True, True)
        value_855 = local_t2p_l3804_9fb21ab27d_849
        value_856 = value_855
        value_857 = value_856
        value_858 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3805_5e3206696f_858 = value_858
        value_860 = "isIndexInRange"
        value_861 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_860,))
        local_t2p_l3806_15eaeeb1c6_861 = value_861
        value_863 = local_t2p_l3662_61f7a59b07_0
        value_864 = _Cell(value_863)
        value_865 = local_t2p_l3674_1a2dc82137_12
        value_866 = _Cell(value_865)
        def value_867(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_868 = capture0._value if not capture0._state else capture0.get()
                value_869 = _Cell(value_868)
                value_870 = capture1._value if not capture1._state else capture1.get()
                value_871 = _storage._copy_e18b50ad06c684(value_870, True)
                value_872 = _Cell(value_871)
                return value_867(value_869, value_872)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10), (state, capture0, capture1,))
        value_873 = value_867(value_864, value_866)
        value_874 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "index=>index>=0&&index<this.options.count", False, True, value_873, True)
        local_t2p_l3807_27974be12e_874 = value_874
        value_876 = local_t2p_l3805_5e3206696f_858
        value_877 = local_t2p_l3806_15eaeeb1c6_861
        value_878 = local_t2p_l3807_27974be12e_874
        value_879 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_876, value_877, value_878, True, True)
        value_880 = local_t2p_l3807_27974be12e_874
        value_881 = value_880
        value_882 = value_881
        value_883 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3808_832fb6602a_883 = value_883
        value_885 = "getMeasurements"
        value_886 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_885,))
        local_t2p_l3809_177c7c6a7e_886 = value_886
        value_888 = local_t2p_l3664_a724dc8c4a_2
        value_889 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_888, True)
        value_890 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_891 = local_t2p_l3662_61f7a59b07_0
        value_892 = _Cell(value_891)
        value_893 = local_t2p_l3674_1a2dc82137_12
        value_894 = _Cell(value_893)
        def value_895(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_896 = capture0._value if not capture0._state else capture0.get()
                value_897 = _Cell(value_896)
                value_898 = capture1._value if not capture1._state else capture1.get()
                value_899 = _storage._copy_e18b50ad06c684(value_898, True)
                value_900 = _Cell(value_899)
                return value_895(value_897, value_900)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef), (state, capture0, capture1,))
        value_901 = value_895(value_892, value_894)
        value_902 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>[this.getMeasurementOptions(),this.itemSizeCacheVersion]", False, True, value_901, True)
        value_903 = _Cell(value_902)
        value_904 = local_t2p_l3662_61f7a59b07_0
        value_905 = _Cell(value_904)
        value_906 = local_t2p_l3674_1a2dc82137_12
        value_907 = _Cell(value_906)
        value_908 = local_t2p_l3663_d4fa74798b_1
        value_909 = _Cell(value_908)
        def value_910(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_911 = capture0._value if not capture0._state else capture0.get()
                value_912 = _Cell(value_911)
                value_913 = capture1._value if not capture1._state else capture1.get()
                value_914 = _storage._copy_e18b50ad06c684(value_913, True)
                value_915 = _Cell(value_914)
                value_916 = capture2._value if not capture2._state else capture2.get()
                value_917 = _Cell(value_916)
                return value_910(value_912, value_915, value_917)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a), (state, capture0, capture1, capture2,))
        value_918 = value_910(value_905, value_907, value_909)
        value_919 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "({count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap},_itemSizeCacheVersion)=>{const itemSizeCache=this.itemSizeCache;if(!enabled){this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();return[]}if(this.laneAssignments.size>count){for(const index of this.laneAssignments.keys())if(index>=count)this.laneAssignments.delete(index)}if(this.lanesChangedFlag){this.lanesChangedFlag=false;this.lanesSettling=true;this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();this.pendingMin=null}if(this.measurementsCache.length===0&&!this.lanesSettling){this.measurementsCache=this.options.initialMeasurementsCache;this.measurementsCache.forEach(item=>{this.itemSizeCache.set(item.key,item.size)})}const min=this.lanesSettling?0:this.pendingMin??0;this.pendingMin=null;if(this.lanesSettling&&this.measurementsCache.length===count)this.lanesSettling=false;if(lanes===1){const need=count*2;let flat=this._flatMeasurements;if(!flat||flat.length<need){const next=new Float64Array(need);if(flat&&min>0)next.set(flat.subarray(0,min*2));flat=next;this._flatMeasurements=flat}let runningStart;if(min===0)runningStart=paddingStart+scrollMargin;else{const prevIdx=min-1;runningStart=flat[prevIdx*2]+flat[prevIdx*2+1]+gap}for(let i=min;i<count;i++){const key=getItemKey(i);const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);flat[i*2]=runningStart;flat[i*2+1]=size;runningStart+=size+gap}const view=createLazyMeasurementsView(count,flat,getItemKey);this.measurementsCache=view;return view}const measurements=this.measurementsCache.slice(0,min);const laneLastIndex=new Array(lanes).fill(void 0);const laneEnds=new Float64Array(lanes);let filledLanes=0;for(let m=0;m<min;m++){const item=measurements[m];if(item){if(laneLastIndex[item.lane]===void 0)filledLanes++;laneLastIndex[item.lane]=m;laneEnds[item.lane]=item.end}}for(let i=min;i<count;i++){const key=getItemKey(i);const cachedLane=this.laneAssignments.get(i);let lane;let start;const shouldCacheLane=laneAssignmentMode===`estimate`||itemSizeCache.has(key);if(cachedLane!==void 0&&this.options.lanes>1){lane=cachedLane;const prevIndex=laneLastIndex[lane];const prevInLane=prevIndex!==void 0?measurements[prevIndex]:void 0;start=prevInLane?prevInLane.end+gap:paddingStart+scrollMargin}else if(filledLanes===lanes){let bestLane=0;let bestEnd=laneEnds[0];let bestIdx=laneLastIndex[0];for(let l=1;l<lanes;l++){const e=laneEnds[l];if(e<bestEnd||e===bestEnd&&laneLastIndex[l]<bestIdx){bestLane=l;bestEnd=e;bestIdx=laneLastIndex[l]}}lane=bestLane;start=bestEnd+gap;if(shouldCacheLane)this.laneAssignments.set(i,lane)}else{lane=i%this.options.lanes;start=paddingStart+scrollMargin;if(shouldCacheLane)this.laneAssignments.set(i,lane)}const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);const end=start+size;measurements[i]={index:i,start,size,end,key,lane};if(laneLastIndex[lane]===void 0)filledLanes++;laneLastIndex[lane]=i;laneEnds[lane]=end}this.measurementsCache=measurements;return measurements}", False, True, value_918, True)
        value_920 = _Cell(value_919)
        value_921 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3810_4555cb7382_921 = value_921
        value_923 = local_t2p_l3810_4555cb7382_921
        value_924 = False
        value_925 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_924,))
        value_926 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_923, "key", value_925, True)
        value_927 = local_t2p_l3810_4555cb7382_921
        value_928 = local_t2p_l3662_61f7a59b07_0
        value_929 = _Cell(value_928)
        value_930 = local_t2p_l3674_1a2dc82137_12
        value_931 = _Cell(value_930)
        def value_932(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_933 = capture0._value if not capture0._state else capture0.get()
                value_934 = _Cell(value_933)
                value_935 = capture1._value if not capture1._state else capture1.get()
                value_936 = _storage._copy_e18b50ad06c684(value_935, True)
                value_937 = _Cell(value_936)
                return value_932(value_934, value_937)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95), (state, capture0, capture1,))
        value_938 = value_932(value_929, value_931)
        value_939 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debug", 0.0, "()=>this.options.debug", False, True, value_938, True)
        value_940 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_927, "debug", value_939, True)
        value_941 = local_t2p_l3810_4555cb7382_921
        value_942 = value_941
        value_943 = _Cell(value_942)
        value_944 = _Vector([value_903, value_920, value_943], 3)
        local_t2p_l3811_3d0f0b9db5_944 = _Cell(value_944)
        value_946 = local_t2p_l3811_3d0f0b9db5_944
        value_947 = value_946
        value_948 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_889, value_890, value_947, "memo", True, True)
        local_t2p_l3812_909b6b106b_948 = value_948
        value_950 = local_t2p_l3808_832fb6602a_883
        value_951 = local_t2p_l3809_177c7c6a7e_886
        value_952 = local_t2p_l3812_909b6b106b_948
        value_953 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_950, value_951, value_952, True, True)
        value_954 = local_t2p_l3812_909b6b106b_948
        value_955 = value_954
        value_956 = value_955
        value_957 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3813_54c1e1b8cc_957 = value_957
        value_959 = "calculateRange"
        value_960 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_959,))
        local_t2p_l3814_710ed1b332_960 = value_960
        value_962 = local_t2p_l3664_a724dc8c4a_2
        value_963 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_962, True)
        value_964 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_965 = local_t2p_l3662_61f7a59b07_0
        value_966 = _Cell(value_965)
        value_967 = local_t2p_l3674_1a2dc82137_12
        value_968 = _Cell(value_967)
        def value_969(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_970 = capture0._value if not capture0._state else capture0.get()
                value_971 = _Cell(value_970)
                value_972 = capture1._value if not capture1._state else capture1.get()
                value_973 = _storage._copy_e18b50ad06c684(value_972, True)
                value_974 = _Cell(value_973)
                return value_969(value_971, value_974)
            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96), (state, capture0, capture1,))
        value_975 = value_969(value_966, value_968)
        value_976 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>[this.getMeasurements(),this.getSize(),this.getScrollOffset(),this.options.lanes]", False, True, value_975, True)
        value_977 = _Cell(value_976)
        value_978 = local_t2p_l3662_61f7a59b07_0
        value_979 = _Cell(value_978)
        value_980 = local_t2p_l3674_1a2dc82137_12
        value_981 = _Cell(value_980)
        value_982 = local_t2p_l3673_2db817e351_11
        value_983 = _Cell(value_982)
        def value_984(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_985 = capture0._value if not capture0._state else capture0.get()
                value_986 = _Cell(value_985)
                value_987 = capture1._value if not capture1._state else capture1.get()
                value_988 = _storage._copy_e18b50ad06c684(value_987, True)
                value_989 = _Cell(value_988)
                value_990 = capture2._value if not capture2._state else capture2.get()
                value_991 = _Cell(value_990)
                return value_984(value_986, value_989, value_991)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835), (state, capture0, capture1, capture2,))
        value_992 = value_984(value_979, value_981, value_983)
        value_993 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 4.0, "(measurements,outerSize,scrollOffset,lanes)=>{if(measurements.length===0||outerSize===0){this.range=null;return null}this.range=calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,lanes===1&&this._flatMeasurements!=null?this._flatMeasurements:null);return this.range}", False, True, value_992, True)
        value_994 = _Cell(value_993)
        value_995 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3815_061a7e1381_995 = value_995
        value_997 = local_t2p_l3815_061a7e1381_995
        value_998 = False
        value_999 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_998,))
        value_1000 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_997, "key", value_999, True)
        value_1001 = local_t2p_l3815_061a7e1381_995
        value_1002 = local_t2p_l3662_61f7a59b07_0
        value_1003 = _Cell(value_1002)
        value_1004 = local_t2p_l3674_1a2dc82137_12
        value_1005 = _Cell(value_1004)
        def value_1006(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1007 = capture0._value if not capture0._state else capture0.get()
                value_1008 = _Cell(value_1007)
                value_1009 = capture1._value if not capture1._state else capture1.get()
                value_1010 = _storage._copy_e18b50ad06c684(value_1009, True)
                value_1011 = _Cell(value_1010)
                return value_1006(value_1008, value_1011)
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02), (state, capture0, capture1,))
        value_1012 = value_1006(value_1003, value_1005)
        value_1013 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debug", 0.0, "()=>this.options.debug", False, True, value_1012, True)
        value_1014 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1001, "debug", value_1013, True)
        value_1015 = local_t2p_l3815_061a7e1381_995
        value_1016 = value_1015
        value_1017 = _Cell(value_1016)
        value_1018 = _Vector([value_977, value_994, value_1017], 3)
        local_t2p_l3816_4c6bffbc8e_1018 = _Cell(value_1018)
        value_1020 = local_t2p_l3816_4c6bffbc8e_1018
        value_1021 = value_1020
        value_1022 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_963, value_964, value_1021, "memo", True, True)
        local_t2p_l3817_5b2c6e5578_1022 = value_1022
        value_1024 = local_t2p_l3813_54c1e1b8cc_957
        value_1025 = local_t2p_l3814_710ed1b332_960
        value_1026 = local_t2p_l3817_5b2c6e5578_1022
        value_1027 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1024, value_1025, value_1026, True, True)
        value_1028 = local_t2p_l3817_5b2c6e5578_1022
        value_1029 = value_1028
        value_1030 = value_1029
        value_1031 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3818_13fe1df2a7_1031 = value_1031
        value_1033 = "getVirtualIndexes"
        value_1034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1033,))
        local_t2p_l3819_ca2b5f0600_1034 = value_1034
        value_1036 = local_t2p_l3664_a724dc8c4a_2
        value_1037 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1036, True)
        value_1038 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_1039 = local_t2p_l3662_61f7a59b07_0
        value_1040 = _Cell(value_1039)
        value_1041 = local_t2p_l3674_1a2dc82137_12
        value_1042 = _Cell(value_1041)
        def value_1043(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1044 = capture0._value if not capture0._state else capture0.get()
                value_1045 = _Cell(value_1044)
                value_1046 = capture1._value if not capture1._state else capture1.get()
                value_1047 = _storage._copy_e18b50ad06c684(value_1046, True)
                value_1048 = _Cell(value_1047)
                return value_1043(value_1045, value_1048)
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938), (state, capture0, capture1,))
        value_1049 = value_1043(value_1040, value_1042)
        value_1050 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{let startIndex=null;let endIndex=null;const range=this.calculateRange();if(range){startIndex=range.startIndex;endIndex=range.endIndex}this.maybeNotify.updateDeps([this.isScrolling,startIndex,endIndex]);return[this.options.rangeExtractor,this.options.overscan,this.options.count,startIndex,endIndex]}", False, True, value_1049, True)
        value_1051 = _Cell(value_1050)
        value_1052 = local_t2p_l3662_61f7a59b07_0
        value_1053 = _Cell(value_1052)
        def value_1054(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_1055 = capture0._value if not capture0._state else capture0.get()
                value_1056 = _Cell(value_1055)
                return value_1054(value_1056)
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767), (state, capture0,))
        value_1057 = value_1054(value_1053)
        value_1058 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 5.0, "(rangeExtractor,overscan,count,startIndex,endIndex)=>{return startIndex===null||endIndex===null?[]:rangeExtractor({startIndex,endIndex,overscan,count})}", False, True, value_1057, True)
        value_1059 = _Cell(value_1058)
        value_1060 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3820_81a148516e_1060 = value_1060
        value_1062 = local_t2p_l3820_81a148516e_1060
        value_1063 = False
        value_1064 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1063,))
        value_1065 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1062, "key", value_1064, True)
        value_1066 = local_t2p_l3820_81a148516e_1060
        value_1067 = local_t2p_l3662_61f7a59b07_0
        value_1068 = _Cell(value_1067)
        value_1069 = local_t2p_l3674_1a2dc82137_12
        value_1070 = _Cell(value_1069)
        def value_1071(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1072 = capture0._value if not capture0._state else capture0.get()
                value_1073 = _Cell(value_1072)
                value_1074 = capture1._value if not capture1._state else capture1.get()
                value_1075 = _storage._copy_e18b50ad06c684(value_1074, True)
                value_1076 = _Cell(value_1075)
                return value_1071(value_1073, value_1076)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1), (state, capture0, capture1,))
        value_1077 = value_1071(value_1068, value_1070)
        value_1078 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debug", 0.0, "()=>this.options.debug", False, True, value_1077, True)
        value_1079 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1066, "debug", value_1078, True)
        value_1080 = local_t2p_l3820_81a148516e_1060
        value_1081 = value_1080
        value_1082 = _Cell(value_1081)
        value_1083 = _Vector([value_1051, value_1059, value_1082], 3)
        local_t2p_l3821_146beb81b8_1083 = _Cell(value_1083)
        value_1085 = local_t2p_l3821_146beb81b8_1083
        value_1086 = value_1085
        value_1087 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1037, value_1038, value_1086, "memo", True, True)
        local_t2p_l3822_cb7d409f9c_1087 = value_1087
        value_1089 = local_t2p_l3818_13fe1df2a7_1031
        value_1090 = local_t2p_l3819_ca2b5f0600_1034
        value_1091 = local_t2p_l3822_cb7d409f9c_1087
        value_1092 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1089, value_1090, value_1091, True, True)
        value_1093 = local_t2p_l3822_cb7d409f9c_1087
        value_1094 = value_1093
        value_1095 = value_1094
        value_1096 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3823_6887b9461c_1096 = value_1096
        value_1098 = "indexFromElement"
        value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1098,))
        local_t2p_l3824_a277c311b8_1099 = value_1099
        value_1101 = local_t2p_l3662_61f7a59b07_0
        value_1102 = _Cell(value_1101)
        value_1103 = local_t2p_l3674_1a2dc82137_12
        value_1104 = _Cell(value_1103)
        def value_1105(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1106 = capture0._value if not capture0._state else capture0.get()
                value_1107 = _Cell(value_1106)
                value_1108 = capture1._value if not capture1._state else capture1.get()
                value_1109 = _storage._copy_e18b50ad06c684(value_1108, True)
                value_1110 = _Cell(value_1109)
                return value_1105(value_1107, value_1110)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011), (state, capture0, capture1,))
        value_1111 = value_1105(value_1102, value_1104)
        value_1112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "node=>{const attributeName=this.options.indexAttribute;const indexStr=node.getAttribute(attributeName);if(!indexStr){console.warn(`Missing attribute name '${attributeName}={index}' on measured element.`);return-1}return parseInt(indexStr,10)}", False, True, value_1111, True)
        local_t2p_l3825_5ebcbcdda4_1112 = value_1112
        value_1114 = local_t2p_l3823_6887b9461c_1096
        value_1115 = local_t2p_l3824_a277c311b8_1099
        value_1116 = local_t2p_l3825_5ebcbcdda4_1112
        value_1117 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1114, value_1115, value_1116, True, True)
        value_1118 = local_t2p_l3825_5ebcbcdda4_1112
        value_1119 = value_1118
        value_1120 = value_1119
        value_1121 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3826_5c914413ce_1121 = value_1121
        value_1123 = "shouldMeasureDuringScroll"
        value_1124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1123,))
        local_t2p_l3827_ad535620fe_1124 = value_1124
        value_1126 = local_t2p_l3662_61f7a59b07_0
        value_1127 = _Cell(value_1126)
        value_1128 = local_t2p_l3674_1a2dc82137_12
        value_1129 = _Cell(value_1128)
        def value_1130(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1131 = capture0._value if not capture0._state else capture0.get()
                value_1132 = _Cell(value_1131)
                value_1133 = capture1._value if not capture1._state else capture1.get()
                value_1134 = _storage._copy_e18b50ad06c684(value_1133, True)
                value_1135 = _Cell(value_1134)
                return value_1130(value_1132, value_1135)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662), (state, capture0, capture1,))
        value_1136 = value_1130(value_1127, value_1129)
        value_1137 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "index=>{var _a;if(!this.scrollState||this.scrollState.behavior!==`smooth`)return true;const scrollIndex=this.scrollState.index??((_a=this.getVirtualItemForOffset(this.scrollState.lastTargetOffset))==null?void 0:_a.index);if(scrollIndex!==void 0&&this.range){const bufferSize=Math.max(this.options.overscan,Math.ceil((this.range.endIndex-this.range.startIndex)/2));const minIndex=Math.max(0,scrollIndex-bufferSize);const maxIndex=Math.min(this.options.count-1,scrollIndex+bufferSize);return index>=minIndex&&index<=maxIndex}return true}", False, True, value_1136, True)
        local_t2p_l3828_e5aa75ccfc_1137 = value_1137
        value_1139 = local_t2p_l3826_5c914413ce_1121
        value_1140 = local_t2p_l3827_ad535620fe_1124
        value_1141 = local_t2p_l3828_e5aa75ccfc_1137
        value_1142 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1139, value_1140, value_1141, True, True)
        value_1143 = local_t2p_l3828_e5aa75ccfc_1137
        value_1144 = value_1143
        value_1145 = value_1144
        value_1146 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3829_357f39158a_1146 = value_1146
        value_1148 = "measureElement"
        value_1149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1148,))
        local_t2p_l3830_ba5cab9088_1149 = value_1149
        value_1151 = local_t2p_l3662_61f7a59b07_0
        value_1152 = _Cell(value_1151)
        value_1153 = local_t2p_l3674_1a2dc82137_12
        value_1154 = _Cell(value_1153)
        def value_1155(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1156 = capture0._value if not capture0._state else capture0.get()
                value_1157 = _Cell(value_1156)
                value_1158 = capture1._value if not capture1._state else capture1.get()
                value_1159 = _storage._copy_e18b50ad06c684(value_1158, True)
                value_1160 = _Cell(value_1159)
                return value_1155(value_1157, value_1160)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f), (state, capture0, capture1,))
        value_1161 = value_1155(value_1152, value_1154)
        value_1162 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "node=>{if(!node){this.elementsCache.forEach((cached,key2)=>{if(!cached.isConnected){this.observer.unobserve(cached);this.elementsCache.delete(key2)}});return}const index=this.indexFromElement(node);if(!this.isIndexInRange(index))return;const key=this.options.getItemKey(index);const prevNode=this.elementsCache.get(key);if(prevNode!==node){if(prevNode)this.observer.unobserve(prevNode);this.observer.observe(node);this.elementsCache.set(key,node)}if((!this.isScrolling||this.scrollState)&&this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,void 0,this))}", False, True, value_1161, True)
        local_t2p_l3831_30659a8606_1162 = value_1162
        value_1164 = local_t2p_l3829_357f39158a_1146
        value_1165 = local_t2p_l3830_ba5cab9088_1149
        value_1166 = local_t2p_l3831_30659a8606_1162
        value_1167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1164, value_1165, value_1166, True, True)
        value_1168 = local_t2p_l3831_30659a8606_1162
        value_1169 = value_1168
        value_1170 = value_1169
        value_1171 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3832_6dbea898f8_1171 = value_1171
        value_1173 = "resizeItem"
        value_1174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1173,))
        local_t2p_l3833_f8543982f4_1174 = value_1174
        value_1176 = local_t2p_l3662_61f7a59b07_0
        value_1177 = _Cell(value_1176)
        value_1178 = local_t2p_l3674_1a2dc82137_12
        value_1179 = _Cell(value_1178)
        def value_1180(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1181 = capture0._value if not capture0._state else capture0.get()
                value_1182 = _Cell(value_1181)
                value_1183 = capture1._value if not capture1._state else capture1.get()
                value_1184 = _storage._copy_e18b50ad06c684(value_1183, True)
                value_1185 = _Cell(value_1184)
                return value_1180(value_1182, value_1185)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4), (state, capture0, capture1,))
        value_1186 = value_1180(value_1177, value_1179)
        value_1187 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(index,size)=>{var _a,_b;if(!this.isIndexInRange(index))return;let cachedSize;let itemStart;let key;const flat=this._flatMeasurements;if(this.options.lanes===1&&flat!==null){key=this.options.getItemKey(index);itemStart=flat[index*2];cachedSize=flat[index*2+1]}else{const item=this.measurementsCache[index];if(!item)return;key=item.key;itemStart=item.start;cachedSize=item.size}const itemSize=this.itemSizeCache.get(key)??cachedSize;const delta=size-itemSize;if(delta!==0){const wasAtEnd=this.options.anchorTo===`end`&&((_a=this.scrollState)==null?void 0:_a.behavior)!==`smooth`&&this.getVirtualDistanceFromEnd()<=this.options.scrollEndThreshold;const prevTotalSize=wasAtEnd?this.getTotalSize():0;const scrollOffsetWithAdj=this.getScrollOffset()+this.scrollAdjustments;const defaultShouldAdjust=!this.itemSizeCache.has(key)?itemStart<scrollOffsetWithAdj:itemStart+itemSize<=scrollOffsetWithAdj&&this.scrollDirection!==`backward`;const shouldAdjustScroll=((_b=this.scrollState)==null?void 0:_b.behavior)!==`smooth`&&(this.shouldAdjustScrollPositionOnItemSizeChange!==void 0?this.shouldAdjustScrollPositionOnItemSizeChange(this.measurementsCache[index]??{index,key,start:itemStart,size:cachedSize,end:itemStart+cachedSize,lane:0},delta,this):defaultShouldAdjust);if(this.pendingMin===null||index<this.pendingMin)this.pendingMin=index;this.itemSizeCache.set(key,size);this.itemSizeCacheVersion++;let adjustedSync=false;if(wasAtEnd)adjustedSync=this.applyScrollAdjustment(this.getTotalSize()-prevTotalSize);else if(shouldAdjustScroll)adjustedSync=this.applyScrollAdjustment(delta);this.notify(adjustedSync)}}", False, True, value_1186, True)
        local_t2p_l3834_c17f036fa3_1187 = value_1187
        value_1189 = local_t2p_l3832_6dbea898f8_1171
        value_1190 = local_t2p_l3833_f8543982f4_1174
        value_1191 = local_t2p_l3834_c17f036fa3_1187
        value_1192 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1189, value_1190, value_1191, True, True)
        value_1193 = local_t2p_l3834_c17f036fa3_1187
        value_1194 = value_1193
        value_1195 = value_1194
        value_1196 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3835_f0ac87b23f_1196 = value_1196
        value_1198 = "getVirtualItems"
        value_1199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1198,))
        local_t2p_l3836_7d9bdd5550_1199 = value_1199
        value_1201 = local_t2p_l3664_a724dc8c4a_2
        value_1202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1201, True)
        value_1203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_1204 = local_t2p_l3662_61f7a59b07_0
        value_1205 = _Cell(value_1204)
        value_1206 = local_t2p_l3674_1a2dc82137_12
        value_1207 = _Cell(value_1206)
        def value_1208(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1209 = capture0._value if not capture0._state else capture0.get()
                value_1210 = _Cell(value_1209)
                value_1211 = capture1._value if not capture1._state else capture1.get()
                value_1212 = _storage._copy_e18b50ad06c684(value_1211, True)
                value_1213 = _Cell(value_1212)
                return value_1208(value_1210, value_1213)
            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019), (state, capture0, capture1,))
        value_1214 = value_1208(value_1205, value_1207)
        value_1215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>[this.getVirtualIndexes(),this.getMeasurements()]", False, True, value_1214, True)
        value_1216 = _Cell(value_1215)
        value_1217 = local_t2p_l3662_61f7a59b07_0
        value_1218 = _Cell(value_1217)
        def value_1219(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23053___8aabe651b1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_1220 = capture0._value if not capture0._state else capture0.get()
                value_1221 = _Cell(value_1220)
                return value_1219(value_1221)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23053___8aabe651b1, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23053___8aabe651b1), (state, capture0,))
        value_1222 = value_1219(value_1218)
        value_1223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(indexes,measurements)=>{const virtualItems=[];for(let k=0,len=indexes.length;k<len;k++){const measurement=measurements[indexes[k]];virtualItems.push(measurement)}return virtualItems}", False, True, value_1222, True)
        value_1224 = _Cell(value_1223)
        value_1225 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3837_a4ca136f03_1225 = value_1225
        value_1227 = local_t2p_l3837_a4ca136f03_1225
        value_1228 = False
        value_1229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1228,))
        value_1230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1227, "key", value_1229, True)
        value_1231 = local_t2p_l3837_a4ca136f03_1225
        value_1232 = local_t2p_l3662_61f7a59b07_0
        value_1233 = _Cell(value_1232)
        value_1234 = local_t2p_l3674_1a2dc82137_12
        value_1235 = _Cell(value_1234)
        def value_1236(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1237 = capture0._value if not capture0._state else capture0.get()
                value_1238 = _Cell(value_1237)
                value_1239 = capture1._value if not capture1._state else capture1.get()
                value_1240 = _storage._copy_e18b50ad06c684(value_1239, True)
                value_1241 = _Cell(value_1240)
                return value_1236(value_1238, value_1241)
            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024), (state, capture0, capture1,))
        value_1242 = value_1236(value_1233, value_1235)
        value_1243 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debug", 0.0, "()=>this.options.debug", False, True, value_1242, True)
        value_1244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1231, "debug", value_1243, True)
        value_1245 = local_t2p_l3837_a4ca136f03_1225
        value_1246 = value_1245
        value_1247 = _Cell(value_1246)
        value_1248 = _Vector([value_1216, value_1224, value_1247], 3)
        local_t2p_l3838_65d1a4a85a_1248 = _Cell(value_1248)
        value_1250 = local_t2p_l3838_65d1a4a85a_1248
        value_1251 = value_1250
        value_1252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1202, value_1203, value_1251, "memo", True, True)
        local_t2p_l3839_b13d9719b8_1252 = value_1252
        value_1254 = local_t2p_l3835_f0ac87b23f_1196
        value_1255 = local_t2p_l3836_7d9bdd5550_1199
        value_1256 = local_t2p_l3839_b13d9719b8_1252
        value_1257 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1254, value_1255, value_1256, True, True)
        value_1258 = local_t2p_l3839_b13d9719b8_1252
        value_1259 = value_1258
        value_1260 = value_1259
        value_1261 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3840_a6c43235c6_1261 = value_1261
        value_1263 = "getVirtualItemForOffset"
        value_1264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1263,))
        local_t2p_l3841_36d9ac32e6_1264 = value_1264
        value_1266 = local_t2p_l3662_61f7a59b07_0
        value_1267 = _Cell(value_1266)
        value_1268 = local_t2p_l3674_1a2dc82137_12
        value_1269 = _Cell(value_1268)
        value_1270 = local_t2p_l3665_f8ee80272b_3
        value_1271 = _Cell(value_1270)
        value_1272 = local_t2p_l3672_feb43a1c7b_10
        value_1273 = _Cell(value_1272)
        def value_1274(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_1275 = capture0._value if not capture0._state else capture0.get()
                value_1276 = _Cell(value_1275)
                value_1277 = capture1._value if not capture1._state else capture1.get()
                value_1278 = _storage._copy_e18b50ad06c684(value_1277, True)
                value_1279 = _Cell(value_1278)
                value_1280 = capture2._value if not capture2._state else capture2.get()
                value_1281 = _Cell(value_1280)
                value_1282 = capture3._value if not capture3._state else capture3.get()
                value_1283 = _Cell(value_1282)
                return value_1274(value_1276, value_1279, value_1281, value_1283)
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e), (state, capture0, capture1, capture2, capture3,))
        value_1284 = value_1274(value_1267, value_1269, value_1271, value_1273)
        value_1285 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "offset=>{const measurements=this.getMeasurements();if(measurements.length===0)return;const flat=this._flatMeasurements;const useFlat=this.options.lanes===1&&flat!=null;return notUndefined(measurements[findNearestBinarySearch(0,measurements.length-1,useFlat?i=>flat[i*2]:i=>notUndefined(measurements[i]).start,offset)])}", False, True, value_1284, True)
        local_t2p_l3842_f330ca5038_1285 = value_1285
        value_1287 = local_t2p_l3840_a6c43235c6_1261
        value_1288 = local_t2p_l3841_36d9ac32e6_1264
        value_1289 = local_t2p_l3842_f330ca5038_1285
        value_1290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1287, value_1288, value_1289, True, True)
        value_1291 = local_t2p_l3842_f330ca5038_1285
        value_1292 = value_1291
        value_1293 = value_1292
        value_1294 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3843_43470a6081_1294 = value_1294
        value_1296 = "getMaxScrollOffset"
        value_1297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1296,))
        local_t2p_l3844_202d9632a3_1297 = value_1297
        value_1299 = local_t2p_l3662_61f7a59b07_0
        value_1300 = _Cell(value_1299)
        value_1301 = local_t2p_l3674_1a2dc82137_12
        value_1302 = _Cell(value_1301)
        def value_1303(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1304 = capture0._value if not capture0._state else capture0.get()
                value_1305 = _Cell(value_1304)
                value_1306 = capture1._value if not capture1._state else capture1.get()
                value_1307 = _storage._copy_e18b50ad06c684(value_1306, True)
                value_1308 = _Cell(value_1307)
                return value_1303(value_1305, value_1308)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642), (state, capture0, capture1,))
        value_1309 = value_1303(value_1300, value_1302)
        value_1310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{if(!this.scrollElement)return 0;if(`scrollHeight`in this.scrollElement)return this.options.horizontal?this.scrollElement.scrollWidth-this.scrollElement.clientWidth:this.scrollElement.scrollHeight-this.scrollElement.clientHeight;else{const doc=this.scrollElement.document.documentElement;return this.options.horizontal?doc.scrollWidth-this.scrollElement.innerWidth:doc.scrollHeight-this.scrollElement.innerHeight}}", False, True, value_1309, True)
        local_t2p_l3845_213399563f_1310 = value_1310
        value_1312 = local_t2p_l3843_43470a6081_1294
        value_1313 = local_t2p_l3844_202d9632a3_1297
        value_1314 = local_t2p_l3845_213399563f_1310
        value_1315 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1312, value_1313, value_1314, True, True)
        value_1316 = local_t2p_l3845_213399563f_1310
        value_1317 = value_1316
        value_1318 = value_1317
        value_1319 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3846_7a872309e4_1319 = value_1319
        value_1321 = "getVirtualDistanceFromEnd"
        value_1322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1321,))
        local_t2p_l3847_641b28ce8b_1322 = value_1322
        value_1324 = local_t2p_l3662_61f7a59b07_0
        value_1325 = _Cell(value_1324)
        value_1326 = local_t2p_l3674_1a2dc82137_12
        value_1327 = _Cell(value_1326)
        def value_1328(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1329 = capture0._value if not capture0._state else capture0.get()
                value_1330 = _Cell(value_1329)
                value_1331 = capture1._value if not capture1._state else capture1.get()
                value_1332 = _storage._copy_e18b50ad06c684(value_1331, True)
                value_1333 = _Cell(value_1332)
                return value_1328(value_1330, value_1333)
            return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61), (state, capture0, capture1,))
        value_1334 = value_1328(value_1325, value_1327)
        value_1335 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{return Math.max(this.getTotalSize()-this.getSize()-this.getScrollOffset(),0)}", False, True, value_1334, True)
        local_t2p_l3848_003e90cef7_1335 = value_1335
        value_1337 = local_t2p_l3846_7a872309e4_1319
        value_1338 = local_t2p_l3847_641b28ce8b_1322
        value_1339 = local_t2p_l3848_003e90cef7_1335
        value_1340 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1337, value_1338, value_1339, True, True)
        value_1341 = local_t2p_l3848_003e90cef7_1335
        value_1342 = value_1341
        value_1343 = value_1342
        value_1344 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3849_6c519710f3_1344 = value_1344
        value_1346 = "getDistanceFromEnd"
        value_1347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1346,))
        local_t2p_l3850_aa3d3e0563_1347 = value_1347
        value_1349 = local_t2p_l3662_61f7a59b07_0
        value_1350 = _Cell(value_1349)
        value_1351 = local_t2p_l3674_1a2dc82137_12
        value_1352 = _Cell(value_1351)
        def value_1353(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1354 = capture0._value if not capture0._state else capture0.get()
                value_1355 = _Cell(value_1354)
                value_1356 = capture1._value if not capture1._state else capture1.get()
                value_1357 = _storage._copy_e18b50ad06c684(value_1356, True)
                value_1358 = _Cell(value_1357)
                return value_1353(value_1355, value_1358)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d), (state, capture0, capture1,))
        value_1359 = value_1353(value_1350, value_1352)
        value_1360 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{return Math.max(this.getMaxScrollOffset()-this.getScrollOffset(),0)}", False, True, value_1359, True)
        local_t2p_l3851_455b25c2f8_1360 = value_1360
        value_1362 = local_t2p_l3849_6c519710f3_1344
        value_1363 = local_t2p_l3850_aa3d3e0563_1347
        value_1364 = local_t2p_l3851_455b25c2f8_1360
        value_1365 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1362, value_1363, value_1364, True, True)
        value_1366 = local_t2p_l3851_455b25c2f8_1360
        value_1367 = value_1366
        value_1368 = value_1367
        value_1369 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3852_b82dc57332_1369 = value_1369
        value_1371 = "isAtEnd"
        value_1372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1371,))
        local_t2p_l3853_5291c51fc2_1372 = value_1372
        value_1374 = local_t2p_l3662_61f7a59b07_0
        value_1375 = _Cell(value_1374)
        value_1376 = local_t2p_l3674_1a2dc82137_12
        value_1377 = _Cell(value_1376)
        def value_1378(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1379 = capture0._value if not capture0._state else capture0.get()
                value_1380 = _Cell(value_1379)
                value_1381 = capture1._value if not capture1._state else capture1.get()
                value_1382 = _storage._copy_e18b50ad06c684(value_1381, True)
                value_1383 = _Cell(value_1382)
                return value_1378(value_1380, value_1383)
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f), (state, capture0, capture1,))
        value_1384 = value_1378(value_1375, value_1377)
        value_1385 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "(threshold=this.options.scrollEndThreshold)=>{return this.getDistanceFromEnd()<=threshold}", False, True, value_1384, True)
        local_t2p_l3854_210158c21c_1385 = value_1385
        value_1387 = local_t2p_l3852_b82dc57332_1369
        value_1388 = local_t2p_l3853_5291c51fc2_1372
        value_1389 = local_t2p_l3854_210158c21c_1385
        value_1390 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1387, value_1388, value_1389, True, True)
        value_1391 = local_t2p_l3854_210158c21c_1385
        value_1392 = value_1391
        value_1393 = value_1392
        value_1394 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3855_1a51f03080_1394 = value_1394
        value_1396 = "getOffsetForAlignment"
        value_1397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1396,))
        local_t2p_l3856_d61eed37bc_1397 = value_1397
        value_1399 = local_t2p_l3662_61f7a59b07_0
        value_1400 = _Cell(value_1399)
        value_1401 = local_t2p_l3674_1a2dc82137_12
        value_1402 = _Cell(value_1401)
        def value_1403(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1404 = capture0._value if not capture0._state else capture0.get()
                value_1405 = _Cell(value_1404)
                value_1406 = capture1._value if not capture1._state else capture1.get()
                value_1407 = _storage._copy_e18b50ad06c684(value_1406, True)
                value_1408 = _Cell(value_1407)
                return value_1403(value_1405, value_1408)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e), (state, capture0, capture1,))
        value_1409 = value_1403(value_1400, value_1402)
        value_1410 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(toOffset,align,itemSize=0)=>{if(!this.scrollElement)return 0;const size=this.getSize();const scrollOffset=this.getScrollOffset();if(align===`auto`)align=toOffset>=scrollOffset+size?`end`:`start`;if(align===`center`)toOffset+=(itemSize-size)/2;else if(align===`end`)toOffset-=size;const maxOffset=this.getMaxScrollOffset();return Math.max(Math.min(maxOffset,toOffset),0)}", False, True, value_1409, True)
        local_t2p_l3857_cee0c1278d_1410 = value_1410
        value_1412 = local_t2p_l3855_1a51f03080_1394
        value_1413 = local_t2p_l3856_d61eed37bc_1397
        value_1414 = local_t2p_l3857_cee0c1278d_1410
        value_1415 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1412, value_1413, value_1414, True, True)
        value_1416 = local_t2p_l3857_cee0c1278d_1410
        value_1417 = value_1416
        value_1418 = value_1417
        value_1419 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3858_0abf269fd6_1419 = value_1419
        value_1421 = "getOffsetForIndex"
        value_1422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1421,))
        local_t2p_l3859_f6d8d74848_1422 = value_1422
        value_1424 = local_t2p_l3662_61f7a59b07_0
        value_1425 = _Cell(value_1424)
        value_1426 = local_t2p_l3674_1a2dc82137_12
        value_1427 = _Cell(value_1426)
        def value_1428(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1429 = capture0._value if not capture0._state else capture0.get()
                value_1430 = _Cell(value_1429)
                value_1431 = capture1._value if not capture1._state else capture1.get()
                value_1432 = _storage._copy_e18b50ad06c684(value_1431, True)
                value_1433 = _Cell(value_1432)
                return value_1428(value_1430, value_1433)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13), (state, capture0, capture1,))
        value_1434 = value_1428(value_1425, value_1427)
        value_1435 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(index,align=`auto`)=>{index=Math.max(0,Math.min(index,this.options.count-1));const size=this.getSize();const scrollOffset=this.getScrollOffset();const item=this.measurementsCache[index];if(!item)return;if(align===`auto`)if(item.end>=scrollOffset+size-this.options.scrollPaddingEnd)align=`end`;else if(item.start<=scrollOffset+this.options.scrollPaddingStart)align=`start`;else return[scrollOffset,align];if(align===`end`&&index===this.options.count-1)return[this.getMaxScrollOffset(),align];const toOffset=align===`end`?item.end+this.options.scrollPaddingEnd:item.start-this.options.scrollPaddingStart;return[this.getOffsetForAlignment(toOffset,align,item.size),align]}", False, True, value_1434, True)
        local_t2p_l3860_fa04b1060c_1435 = value_1435
        value_1437 = local_t2p_l3858_0abf269fd6_1419
        value_1438 = local_t2p_l3859_f6d8d74848_1422
        value_1439 = local_t2p_l3860_fa04b1060c_1435
        value_1440 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1437, value_1438, value_1439, True, True)
        value_1441 = local_t2p_l3860_fa04b1060c_1435
        value_1442 = value_1441
        value_1443 = value_1442
        value_1444 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3861_92adf6d81c_1444 = value_1444
        value_1446 = "scrollToOffset"
        value_1447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1446,))
        local_t2p_l3862_a481ae4b29_1447 = value_1447
        value_1449 = local_t2p_l3662_61f7a59b07_0
        value_1450 = _Cell(value_1449)
        value_1451 = local_t2p_l3674_1a2dc82137_12
        value_1452 = _Cell(value_1451)
        def value_1453(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1454 = capture0._value if not capture0._state else capture0.get()
                value_1455 = _Cell(value_1454)
                value_1456 = capture1._value if not capture1._state else capture1.get()
                value_1457 = _storage._copy_e18b50ad06c684(value_1456, True)
                value_1458 = _Cell(value_1457)
                return value_1453(value_1455, value_1458)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f), (state, capture0, capture1,))
        value_1459 = value_1453(value_1450, value_1452)
        value_1460 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(toOffset,{align=`start`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;const offset=this.getOffsetForAlignment(toOffset,align);const now=this.now();this.scrollState={index:null,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()}", False, True, value_1459, True)
        local_t2p_l3863_7ccb64ff63_1460 = value_1460
        value_1462 = local_t2p_l3861_92adf6d81c_1444
        value_1463 = local_t2p_l3862_a481ae4b29_1447
        value_1464 = local_t2p_l3863_7ccb64ff63_1460
        value_1465 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1462, value_1463, value_1464, True, True)
        value_1466 = local_t2p_l3863_7ccb64ff63_1460
        value_1467 = value_1466
        value_1468 = value_1467
        value_1469 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3864_a42751628a_1469 = value_1469
        value_1471 = "scrollToIndex"
        value_1472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1471,))
        local_t2p_l3865_e200b06c18_1472 = value_1472
        value_1474 = local_t2p_l3662_61f7a59b07_0
        value_1475 = _Cell(value_1474)
        value_1476 = local_t2p_l3674_1a2dc82137_12
        value_1477 = _Cell(value_1476)
        def value_1478(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1479 = capture0._value if not capture0._state else capture0.get()
                value_1480 = _Cell(value_1479)
                value_1481 = capture1._value if not capture1._state else capture1.get()
                value_1482 = _storage._copy_e18b50ad06c684(value_1481, True)
                value_1483 = _Cell(value_1482)
                return value_1478(value_1480, value_1483)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105), (state, capture0, capture1,))
        value_1484 = value_1478(value_1475, value_1477)
        value_1485 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(index,{align:initialAlign=`auto`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;index=Math.max(0,Math.min(index,this.options.count-1));const offsetInfo=this.getOffsetForIndex(index,initialAlign);if(!offsetInfo)return;const[offset,align]=offsetInfo;const now=this.now();this.scrollState={index,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()}", False, True, value_1484, True)
        local_t2p_l3866_5ccf54ee2d_1485 = value_1485
        value_1487 = local_t2p_l3864_a42751628a_1469
        value_1488 = local_t2p_l3865_e200b06c18_1472
        value_1489 = local_t2p_l3866_5ccf54ee2d_1485
        value_1490 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1487, value_1488, value_1489, True, True)
        value_1491 = local_t2p_l3866_5ccf54ee2d_1485
        value_1492 = value_1491
        value_1493 = value_1492
        value_1494 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3867_e7565cc0e4_1494 = value_1494
        value_1496 = "scrollBy"
        value_1497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1496,))
        local_t2p_l3868_c5379fbb25_1497 = value_1497
        value_1499 = local_t2p_l3662_61f7a59b07_0
        value_1500 = _Cell(value_1499)
        value_1501 = local_t2p_l3674_1a2dc82137_12
        value_1502 = _Cell(value_1501)
        def value_1503(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1504 = capture0._value if not capture0._state else capture0.get()
                value_1505 = _Cell(value_1504)
                value_1506 = capture1._value if not capture1._state else capture1.get()
                value_1507 = _storage._copy_e18b50ad06c684(value_1506, True)
                value_1508 = _Cell(value_1507)
                return value_1503(value_1505, value_1508)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94), (state, capture0, capture1,))
        value_1509 = value_1503(value_1500, value_1502)
        value_1510 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(delta,{behavior=`auto`}={})=>{const offset=this.getScrollOffset()+delta;const now=this.now();this.scrollState={index:null,align:`start`,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()}", False, True, value_1509, True)
        local_t2p_l3869_0722a4e760_1510 = value_1510
        value_1512 = local_t2p_l3867_e7565cc0e4_1494
        value_1513 = local_t2p_l3868_c5379fbb25_1497
        value_1514 = local_t2p_l3869_0722a4e760_1510
        value_1515 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1512, value_1513, value_1514, True, True)
        value_1516 = local_t2p_l3869_0722a4e760_1510
        value_1517 = value_1516
        value_1518 = value_1517
        value_1519 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3870_f0ca896722_1519 = value_1519
        value_1521 = "scrollToEnd"
        value_1522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1521,))
        local_t2p_l3871_512b1a6e06_1522 = value_1522
        value_1524 = local_t2p_l3662_61f7a59b07_0
        value_1525 = _Cell(value_1524)
        value_1526 = local_t2p_l3674_1a2dc82137_12
        value_1527 = _Cell(value_1526)
        def value_1528(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1529 = capture0._value if not capture0._state else capture0.get()
                value_1530 = _Cell(value_1529)
                value_1531 = capture1._value if not capture1._state else capture1.get()
                value_1532 = _storage._copy_e18b50ad06c684(value_1531, True)
                value_1533 = _Cell(value_1532)
                return value_1528(value_1530, value_1533)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77), (state, capture0, capture1,))
        value_1534 = value_1528(value_1525, value_1527)
        value_1535 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "({behavior=`auto`}={})=>{if(this.options.count>0){this.scrollToIndex(this.options.count-1,{align:`end`,behavior});return}this.scrollToOffset(Math.max(this.getTotalSize()-this.getSize(),0),{behavior})}", False, True, value_1534, True)
        local_t2p_l3872_e74b92c07b_1535 = value_1535
        value_1537 = local_t2p_l3870_f0ca896722_1519
        value_1538 = local_t2p_l3871_512b1a6e06_1522
        value_1539 = local_t2p_l3872_e74b92c07b_1535
        value_1540 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1537, value_1538, value_1539, True, True)
        value_1541 = local_t2p_l3872_e74b92c07b_1535
        value_1542 = value_1541
        value_1543 = value_1542
        value_1544 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3873_eddbc3eac8_1544 = value_1544
        value_1546 = "getTotalSize"
        value_1547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1546,))
        local_t2p_l3874_b49b831bde_1547 = value_1547
        value_1549 = local_t2p_l3662_61f7a59b07_0
        value_1550 = _Cell(value_1549)
        value_1551 = local_t2p_l3674_1a2dc82137_12
        value_1552 = _Cell(value_1551)
        def value_1553(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_26864___389a80e8d8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1554 = capture0._value if not capture0._state else capture0.get()
                value_1555 = _Cell(value_1554)
                value_1556 = capture1._value if not capture1._state else capture1.get()
                value_1557 = _storage._copy_e18b50ad06c684(value_1556, True)
                value_1558 = _Cell(value_1557)
                return value_1553(value_1555, value_1558)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_26864___389a80e8d8, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_26864___389a80e8d8), (state, capture0, capture1,))
        value_1559 = value_1553(value_1550, value_1552)
        value_1560 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{var _a;const measurements=this.getMeasurements();let end;if(measurements.length===0)end=this.options.paddingStart;else if(this.options.lanes===1){const lastIdx=measurements.length-1;const flat=this._flatMeasurements;if(flat!=null)end=flat[lastIdx*2]+flat[lastIdx*2+1];else end=((_a=measurements[lastIdx])==null?void 0:_a.end)??0}else{const endByLane=Array(this.options.lanes).fill(null);let endIndex=measurements.length-1;while(endIndex>=0&&endByLane.some(val=>val===null)){const item=measurements[endIndex];if(endByLane[item.lane]===null)endByLane[item.lane]=item.end;endIndex--}end=Math.max(...endByLane.filter(val=>val!==null))}return Math.max(end-this.options.scrollMargin+this.options.paddingEnd,0)}", False, True, value_1559, True)
        local_t2p_l3875_7d3782a292_1560 = value_1560
        value_1562 = local_t2p_l3873_eddbc3eac8_1544
        value_1563 = local_t2p_l3874_b49b831bde_1547
        value_1564 = local_t2p_l3875_7d3782a292_1560
        value_1565 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1562, value_1563, value_1564, True, True)
        value_1566 = local_t2p_l3875_7d3782a292_1560
        value_1567 = value_1566
        value_1568 = value_1567
        value_1569 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3876_9e67303504_1569 = value_1569
        value_1571 = "takeSnapshot"
        value_1572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1571,))
        local_t2p_l3877_898598f1f3_1572 = value_1572
        value_1574 = local_t2p_l3662_61f7a59b07_0
        value_1575 = _Cell(value_1574)
        value_1576 = local_t2p_l3674_1a2dc82137_12
        value_1577 = _Cell(value_1576)
        def value_1578(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1579 = capture0._value if not capture0._state else capture0.get()
                value_1580 = _Cell(value_1579)
                value_1581 = capture1._value if not capture1._state else capture1.get()
                value_1582 = _storage._copy_e18b50ad06c684(value_1581, True)
                value_1583 = _Cell(value_1582)
                return value_1578(value_1580, value_1583)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987), (state, capture0, capture1,))
        value_1584 = value_1578(value_1575, value_1577)
        value_1585 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{const snapshot=[];if(this.itemSizeCache.size===0)return snapshot;const m=this.getMeasurements();for(const item of m)if(item&&this.itemSizeCache.has(item.key))snapshot.push({index:item.index,key:item.key,start:item.start,size:item.size,end:item.end,lane:item.lane});return snapshot}", False, True, value_1584, True)
        local_t2p_l3878_0b55a940d4_1585 = value_1585
        value_1587 = local_t2p_l3876_9e67303504_1569
        value_1588 = local_t2p_l3877_898598f1f3_1572
        value_1589 = local_t2p_l3878_0b55a940d4_1585
        value_1590 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1587, value_1588, value_1589, True, True)
        value_1591 = local_t2p_l3878_0b55a940d4_1585
        value_1592 = value_1591
        value_1593 = value_1592
        value_1594 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3879_8f0a91fd1c_1594 = value_1594
        value_1596 = "_scrollToOffset"
        value_1597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1596,))
        local_t2p_l3880_8562d86ede_1597 = value_1597
        value_1599 = local_t2p_l3662_61f7a59b07_0
        value_1600 = _Cell(value_1599)
        value_1601 = local_t2p_l3674_1a2dc82137_12
        value_1602 = _Cell(value_1601)
        def value_1603(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1604 = capture0._value if not capture0._state else capture0.get()
                value_1605 = _Cell(value_1604)
                value_1606 = capture1._value if not capture1._state else capture1.get()
                value_1607 = _storage._copy_e18b50ad06c684(value_1606, True)
                value_1608 = _Cell(value_1607)
                return value_1603(value_1605, value_1608)
            return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15), (state, capture0, capture1,))
        value_1609 = value_1603(value_1600, value_1602)
        value_1610 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(offset,{adjustments,behavior})=>{this._intendedScrollOffset=offset+(adjustments??0);this.options.scrollToFn(offset,{behavior,adjustments},this)}", False, True, value_1609, True)
        local_t2p_l3881_7c32a11c9d_1610 = value_1610
        value_1612 = local_t2p_l3879_8f0a91fd1c_1594
        value_1613 = local_t2p_l3880_8562d86ede_1597
        value_1614 = local_t2p_l3881_7c32a11c9d_1610
        value_1615 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1612, value_1613, value_1614, True, True)
        value_1616 = local_t2p_l3881_7c32a11c9d_1610
        value_1617 = value_1616
        value_1618 = value_1617
        value_1619 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3882_dec969d01c_1619 = value_1619
        value_1621 = "measure"
        value_1622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1621,))
        local_t2p_l3883_43b2620de2_1622 = value_1622
        value_1624 = local_t2p_l3662_61f7a59b07_0
        value_1625 = _Cell(value_1624)
        value_1626 = local_t2p_l3674_1a2dc82137_12
        value_1627 = _Cell(value_1626)
        def value_1628(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_1629 = capture0._value if not capture0._state else capture0.get()
                value_1630 = _Cell(value_1629)
                value_1631 = capture1._value if not capture1._state else capture1.get()
                value_1632 = _storage._copy_e18b50ad06c684(value_1631, True)
                value_1633 = _Cell(value_1632)
                return value_1628(value_1630, value_1633)
            return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1), (state, capture0, capture1,))
        value_1634 = value_1628(value_1625, value_1627)
        value_1635 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this.pendingMin=null;this.itemSizeCache.clear();this.laneAssignments.clear();this.itemSizeCacheVersion++;this.notify(false)}", False, True, value_1634, True)
        local_t2p_l3884_1986341455_1635 = value_1635
        value_1637 = local_t2p_l3882_dec969d01c_1619
        value_1638 = local_t2p_l3883_43b2620de2_1622
        value_1639 = local_t2p_l3884_1986341455_1635
        value_1640 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1637, value_1638, value_1639, True, True)
        value_1641 = local_t2p_l3884_1986341455_1635
        value_1642 = value_1641
        value_1643 = value_1642
        value_1644 = local_t2p_l3674_1a2dc82137_12
        local_t2p_l3885_435185c1ee_1644 = value_1644
        value_1646 = local_t2p_l3885_435185c1ee_1644
        value_1647 = "setOptions"
        value_1648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1647,))
        value_1649 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1646, value_1648, True)
        local_t2p_l3886_9218b70aac_1649 = value_1649
        value_1651 = local_t2p_l3885_435185c1ee_1644
        value_1652 = local_t2p_l3886_9218b70aac_1649
        value_1653 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1651, value_1652, True)
        local_t2p_l3887_4b392d64ea_1653 = value_1653
        value_1655 = local_t2p_l3887_4b392d64ea_1653
        value_1656 = local_t2p_l3885_435185c1ee_1644
        value_1657 = local_t2p_l3886_9218b70aac_1649
        value_1658 = local_t2p_l3675_fade0ef370_13
        value_1659 = _Cell(value_1658)
        value_1660 = _Vector([value_1659], 1)
        local_t2p_l3888_ae2169f0e5_1660 = _Cell(value_1660)
        value_1662 = local_t2p_l3888_ae2169f0e5_1660
        value_1663 = value_1662
        value_1664 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1655, value_1656, value_1657, value_1663, True)
        value_1665 = value_1664
        value_1666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1666
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0 = False
def fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0(state, local_t2p_l3948_6ebfd61db1_0, local_t2p_l3949_d2d2cf3860_1, local_t2p_l3950_97c0fce270_2, local_t2p_l3951_5c02dfc732_3, local_t2p_l3952_1bfecdb59d_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0"
    if not _by_value:
        local_t2p_l3948_6ebfd61db1_0 = local_t2p_l3948_6ebfd61db1_0._value if not local_t2p_l3948_6ebfd61db1_0._state else local_t2p_l3948_6ebfd61db1_0.get()
        local_t2p_l3949_d2d2cf3860_1 = local_t2p_l3949_d2d2cf3860_1._value if not local_t2p_l3949_d2d2cf3860_1._state else local_t2p_l3949_d2d2cf3860_1.get()
        local_t2p_l3950_97c0fce270_2 = local_t2p_l3950_97c0fce270_2._value if not local_t2p_l3950_97c0fce270_2._state else local_t2p_l3950_97c0fce270_2.get()
        local_t2p_l3952_1bfecdb59d_4 = local_t2p_l3952_1bfecdb59d_4._value if not local_t2p_l3952_1bfecdb59d_4._state else local_t2p_l3952_1bfecdb59d_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0, unit_9e9201baafa1
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0 = True
    try:
        value_6 = local_t2p_l3948_6ebfd61db1_0
        value_7 = local_t2p_l3952_1bfecdb59d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3949_d2d2cf3860_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3950_97c0fce270_2
        value_12 = _Cell(value_11)
        value_13 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e = False
def fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e(state, local_t2p_l3971_c2edeb8537_0, local_t2p_l3972_7f885f5225_1, local_t2p_l3973_1c11759685_2, local_t2p_l3974_feccb46f36_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e"
    if not _by_value:
        local_t2p_l3971_c2edeb8537_0 = local_t2p_l3971_c2edeb8537_0._value if not local_t2p_l3971_c2edeb8537_0._state else local_t2p_l3971_c2edeb8537_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e = True
    try:
        value_5 = local_t2p_l3971_c2edeb8537_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e(state, local_t2p_l3975_583f97c7e8_0, local_t2p_l3976_eb1f63db46_1, local_t2p_l3977_61a4bd5ac0_2, local_t2p_l3978_27a17abb03_3, local_t2p_l3979_09aa3d56b4_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e"
    if not _by_value:
        local_t2p_l3975_583f97c7e8_0 = local_t2p_l3975_583f97c7e8_0._value if not local_t2p_l3975_583f97c7e8_0._state else local_t2p_l3975_583f97c7e8_0.get()
        local_t2p_l3976_eb1f63db46_1 = local_t2p_l3976_eb1f63db46_1._value if not local_t2p_l3976_eb1f63db46_1._state else local_t2p_l3976_eb1f63db46_1.get()
        local_t2p_l3977_61a4bd5ac0_2 = local_t2p_l3977_61a4bd5ac0_2._value if not local_t2p_l3977_61a4bd5ac0_2._state else local_t2p_l3977_61a4bd5ac0_2.get()
        local_t2p_l3979_09aa3d56b4_4 = local_t2p_l3979_09aa3d56b4_4._value if not local_t2p_l3979_09aa3d56b4_4._state else local_t2p_l3979_09aa3d56b4_4.get()
    try:
        value_6 = local_t2p_l3975_583f97c7e8_0
        value_7 = local_t2p_l3979_09aa3d56b4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3976_eb1f63db46_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3977_61a4bd5ac0_2
        value_12 = _Cell(value_11)
        value_13 = fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
