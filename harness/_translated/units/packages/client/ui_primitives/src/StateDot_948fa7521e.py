# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_StateD_1c58721b57 = False
def fn_packages_client_ui_primitives_src_StateD_1c58721b57(state, local_t2p_l17156_7202048282_0, local_t2p_l17157_0a79e6d108_1, local_t2p_l17158_5f6d4c3caf_2, local_t2p_l17159_90813ffaf8_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_1c58721b57"
    global _linked_fn_packages_client_ui_primitives_src_StateD_1c58721b57, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_ui_primitives_src_StateD_1c58721b57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_ui_primitives_src_StateD_1c58721b57 = True
    with state._heap.frame(state, (local_t2p_l17156_7202048282_0, local_t2p_l17157_0a79e6d108_1, local_t2p_l17158_5f6d4c3caf_2, local_t2p_l17159_90813ffaf8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17159_90813ffaf8_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_7, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_11,))
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_13)
                if value_14:
                    try:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_15)
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = _Cell("packages_client_ui_primitives_src_StateDot_tsx:1159")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("pinSpinner")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(1.0)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                def value_22():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_ui_primitives_src_StateD_f1a3146393(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_22()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_f1a3146393, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_f1a3146393), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_16, value_17, value_18, value_19, value_20, value_21, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l17159_90813ffaf8_3.get()
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_31], 1)
                        local_t2p_l17160_7eb7c05408_32 = _roots.bind(_Cell(value_32))
                    finally:
                        _roots.heap.poll()
                    value_34 = _roots.keep(local_t2p_l17160_7eb7c05408_32)
                    value_35 = _roots.keep(value_34)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("pinSpinner")
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_26, value_28, value_36, value_37, value_38)
                _roots.operands[-1].append(value_39)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l17159_90813ffaf8_3.get()
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        local_t2p_l17161_2c67278165_41 = _roots.bind(_Cell(value_41))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l17161_2c67278165_41.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = "addEventListener"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_46,))
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_45, value_48)
                        _roots.operands[-1].append(value_49)
                        local_t2p_l17162_a615406e53_49 = _roots.bind(_Cell(value_49))
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l17161_2c67278165_41.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = local_t2p_l17162_a615406e53_49.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_53, value_56)
                        _roots.operands[-1].append(value_57)
                        local_t2p_l17163_853b1933f3_57 = _roots.bind(_Cell(value_57))
                    value_59 = local_t2p_l17163_853b1933f3_57.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = local_t2p_l17161_2c67278165_41.get()
                    _roots.operands[-1].append(value_62)
                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                    _roots.operands[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = local_t2p_l17162_a615406e53_49.get()
                    _roots.operands[-1].append(value_65)
                    value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                    _roots.operands[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _roots.operands[-1].append(value_67)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_68 = "animationstart"
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_68,))
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell("")
                            _roots.operands[-1].append(value_71)
                            value_72 = _Cell(0.0)
                            _roots.operands[-1].append(value_72)
                            value_73 = _Cell("")
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell(False)
                            _roots.operands[-1].append(value_74)
                            value_75 = _Cell(True)
                            _roots.operands[-1].append(value_75)
                            value_76 = local_t2p_l17159_90813ffaf8_3.get()
                            _roots.operands[-1].append(value_76)
                            value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            def value_79(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_packages_client_ui_primitives_src_StateD_3f170dc864(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_80 = capture0.get()
                                    value_81 = _storage._copy_37f69ecb266d05(value_80, True)
                                    value_82 = _Cell(value_81)
                                    return value_79(value_82)
                                return _Function(fn_packages_client_ui_primitives_src_StateD_3f170dc864, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_3f170dc864), (state, capture0,))
                            value_83 = _roots.keep(value_79(value_78))
                            value_84 = _Cell(value_83)
                            _roots.operands[-1].append(value_84)
                            value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_71, value_72, value_73, value_74, value_75, value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_70, value_86], 2))
                            local_t2p_l17164_0c071626ec_87 = _roots.bind(_Cell(value_87))
                        value_89 = _roots.keep(local_t2p_l17164_0c071626ec_87)
                        value_90 = _roots.keep(value_89)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_61, value_64, value_67, value_91)
                    _roots.operands[-1].append(value_92)
                    value_93 = _roots.keep(value_92)
            try:
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_0eb8e85144 = False
def fn_packages_client_ui_primitives_src_StateD_0eb8e85144(state, local_t2p_l17165_64118528d5_0, local_t2p_l17166_e91500e59f_1, local_t2p_l17167_d274a427e7_2, local_t2p_l17168_6a3c7c744c_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_0eb8e85144"
    global _linked_fn_packages_client_ui_primitives_src_StateD_0eb8e85144, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_StateD_0eb8e85144:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_StateD_0eb8e85144 = True
    with state._heap.frame(state, (local_t2p_l17165_64118528d5_0, local_t2p_l17166_e91500e59f_1, local_t2p_l17167_d274a427e7_2, local_t2p_l17168_6a3c7c744c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("spinner")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l17169_26e2afbb64_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l17169_26e2afbb64_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l17168_6a3c7c744c_3.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_10, value_13)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_15 = local_t2p_l17169_26e2afbb64_7.get()
                                        _roots.operands[-1].append(value_15)
                                        value_16 = _Cell(value_15)
                                        _roots.operands[-1].append(value_16)
                                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_16)
                                        _roots.operands[-1].append(value_17)
                                        local_t2p_l17170_a213ff61f7_17 = _roots.bind(_Cell(value_17))
                                    with _roots.heap.statement_context:
                                        value_19 = local_t2p_l17170_a213ff61f7_17.get()
                                        _roots.operands[-1].append(value_19)
                                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                        _roots.operands[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _roots.operands[-1].append(value_21)
                                        value_22 = "getAnimations"
                                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_22,))
                                        _roots.operands[-1].append(value_23)
                                        value_24 = _Cell(value_23)
                                        _roots.operands[-1].append(value_24)
                                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_21, value_24)
                                        _roots.operands[-1].append(value_25)
                                        local_t2p_l17171_0dde73e9a0_25 = _roots.bind(_Cell(value_25))
                                    with _roots.heap.statement_context:
                                        value_27 = local_t2p_l17170_a213ff61f7_17.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = local_t2p_l17171_0dde73e9a0_25.get()
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_29, value_32)
                                        _roots.operands[-1].append(value_33)
                                        local_t2p_l17172_541f09572c_33 = _roots.bind(_Cell(value_33))
                                    value_35 = local_t2p_l17172_541f09572c_33.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._read_tag_37f69ecb266d05(value_35, _roots.operands[-1])
                                    value_37 = value_36 == 0
                                    value_38 = value_37
                                    if not value_37:
                                        value_39 = local_t2p_l17172_541f09572c_33.get()
                                        _roots.operands[-1].append(value_39)
                                        value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                                        value_41 = value_40 == 1
                                        value_38 = value_41
                                    if value_38:
                                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        _roots.operands[-1].append(value_43)
                                        value_42 = value_43
                                    else:
                                        value_44 = local_t2p_l17172_541f09572c_33.get()
                                        _roots.operands[-1].append(value_44)
                                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                        _roots.operands[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = local_t2p_l17170_a213ff61f7_17.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _roots.operands[-1].append(value_49)
                                        value_50 = local_t2p_l17171_0dde73e9a0_25.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _roots.operands[-1].append(value_52)
                                        def value_53():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                            _roots.operands[-1].append(value_54)
                                                            local_t2p_l17173_62963207b7_54 = _roots.bind(_Cell(value_54))
                                                        with _roots.heap.statement_context:
                                                            value_56 = local_t2p_l17173_62963207b7_54.get()
                                                            _roots.operands[-1].append(value_56)
                                                            value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                                            _roots.operands[-1].append(value_57)
                                                            value_58 = _Cell(value_57)
                                                            _roots.operands[-1].append(value_58)
                                                            value_59 = _Cell("subtree")
                                                            _roots.operands[-1].append(value_59)
                                                            value_60 = True
                                                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_60,))
                                                            _roots.operands[-1].append(value_61)
                                                            value_62 = _Cell(value_61)
                                                            _roots.operands[-1].append(value_62)
                                                            value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_58, value_59, value_62)
                                                        value_64 = local_t2p_l17173_62963207b7_54.get()
                                                        _roots.operands[-1].append(value_64)
                                                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                                        _roots.operands[-1].append(value_65)
                                                        value_66 = _roots.keep(value_65)
                                                    value_67 = _Cell(value_66)
                                                    _roots.operands[-1].append(value_67)
                                                    value_68 = _roots.keep(_Vector([value_67], 1))
                                                    local_t2p_l17174_b8f618a25e_68 = _roots.bind(_Cell(value_68))
                                                value_70 = _roots.keep(local_t2p_l17174_b8f618a25e_68)
                                                value_71 = _roots.keep(value_70)
                                            return value_71
                                        value_72 = _roots.keep(value_53())
                                        value_73 = _Cell(value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_46, value_49, value_52, value_73)
                                        _roots.operands[-1].append(value_74)
                                        value_42 = value_74
                                    value_75 = _roots.keep(value_42)
                                local_t2p_l17175_dd7b81588e_75 = _roots.bind(_Cell(value_75))
                            value_77 = local_t2p_l17175_dd7b81588e_75.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = _storage._read_tag_37f69ecb266d05(value_77, _roots.operands[-1])
                            value_79 = value_78 == 0
                            value_80 = value_79
                            if not value_79:
                                value_81 = local_t2p_l17175_dd7b81588e_75.get()
                                _roots.operands[-1].append(value_81)
                                value_82 = _storage._read_tag_37f69ecb266d05(value_81, _roots.operands[-1])
                                value_83 = value_82 == 1
                                value_80 = value_83
                            if value_80:
                                with _roots.heap.scope_context:
                                    try:
                                        value_85 = _Vector([], 0)
                                        local_t2p_l17176_cbfa39acce_85 = _roots.bind(_Cell(value_85))
                                    finally:
                                        _roots.heap.poll()
                                    value_87 = _roots.keep(local_t2p_l17176_cbfa39acce_85)
                                    value_88 = _roots.keep(value_87)
                                value_89 = _Cell(value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_89)
                                _roots.operands[-1].append(value_90)
                                value_84 = value_90
                            else:
                                value_91 = local_t2p_l17175_dd7b81588e_75.get()
                                _roots.operands[-1].append(value_91)
                                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                                _roots.operands[-1].append(value_92)
                                value_84 = value_92
                            value_93 = _roots.keep(value_84)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_94)
                        _roots.operands[-1].append(value_95)
                        local_t2p_l17177_9b4969df53_95 = _roots.bind(_Cell(value_95))
                    with _roots.heap.statement_context:
                        value_97 = local_t2p_l17177_9b4969df53_95.get()
                        _roots.operands[-1].append(value_97)
                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell(0.0)
                        _roots.operands[-1].append(value_100)
                        value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_99, value_100)
                        local_t2p_l17178_4657c94b25_101 = value_101
                    with _roots.heap.statement_context:
                        value_103 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_105 = local_t2p_l17178_4657c94b25_101
                                            value_106 = value_105 >= 0.0
                                            value_107 = value_106
                                        finally:
                                            _roots.heap.poll()
                                        if not value_107:
                                            break
                                        try:
                                            def value_108():
                                                nonlocal local_t2p_l17178_4657c94b25_101
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_109 = local_t2p_l17177_9b4969df53_95.get()
                                                        _roots.operands[-1].append(value_109)
                                                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                                        _roots.operands[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _roots.operands[-1].append(value_111)
                                                        value_112 = local_t2p_l17178_4657c94b25_101
                                                        value_113 = _Cell(value_112)
                                                        _roots.operands[-1].append(value_113)
                                                        value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_111, value_113)
                                                        _roots.operands[-1].append(value_114)
                                                        local_t2p_l17179_7582ee128c_114 = _roots.bind(_Cell(value_114))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_116 = local_t2p_l17179_7582ee128c_114.get()
                                                                value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                                                local_t2p_l17180_f8d2e64143_117 = _roots.bind(_Cell(value_117))
                                                            finally:
                                                                _roots.heap.poll()
                                                            try:
                                                                value_119 = "startTime"
                                                                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_119,))
                                                                local_t2p_l17181_f8d9994700_120 = _roots.bind(_Cell(value_120))
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_122 = 0.0
                                                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_122,))
                                                                    local_t2p_l17182_d02fe3a489_123 = _roots.bind(_Cell(value_123))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                with _roots.heap.statement_context:
                                                                    value_125 = local_t2p_l17180_f8d2e64143_117.get()
                                                                    _roots.operands[-1].append(value_125)
                                                                    value_126 = _storage._copy_37f69ecb266d05(value_125, False)
                                                                    _roots.operands[-1].append(value_126)
                                                                    value_127 = _Cell(value_126)
                                                                    _roots.operands[-1].append(value_127)
                                                                    value_128 = local_t2p_l17181_f8d9994700_120.get()
                                                                    _roots.operands[-1].append(value_128)
                                                                    value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                                                                    _roots.operands[-1].append(value_129)
                                                                    value_130 = _Cell(value_129)
                                                                    _roots.operands[-1].append(value_130)
                                                                    value_131 = local_t2p_l17182_d02fe3a489_123.get()
                                                                    _roots.operands[-1].append(value_131)
                                                                    value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                                                                    _roots.operands[-1].append(value_132)
                                                                    value_133 = _Cell(value_132)
                                                                    _roots.operands[-1].append(value_133)
                                                                    value_134 = _Cell(True)
                                                                    _roots.operands[-1].append(value_134)
                                                                    value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_127, value_130, value_133, value_134)
                                                                value_136 = local_t2p_l17182_d02fe3a489_123.get()
                                                                _roots.operands[-1].append(value_136)
                                                                value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                                                                _roots.operands[-1].append(value_137)
                                                                value_138 = _roots.keep(value_137)
                                                            value_139 = _roots.keep(value_138)
                                            value_108()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_140():
                                                nonlocal local_t2p_l17178_4657c94b25_101
                                                with _roots.heap.statement_context:
                                                    value_141 = local_t2p_l17177_9b4969df53_95.get()
                                                    _roots.operands[-1].append(value_141)
                                                    value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                                    _roots.operands[-1].append(value_142)
                                                    value_143 = _Cell(value_142)
                                                    _roots.operands[-1].append(value_143)
                                                    value_144 = local_t2p_l17178_4657c94b25_101
                                                    value_145 = value_144 + 1.0
                                                    value_146 = _Cell(value_145)
                                                    _roots.operands[-1].append(value_146)
                                                    value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_143, value_146)
                                                    local_t2p_l17178_4657c94b25_101 = value_147
                                            value_140()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_104:
                                if value_104.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l17183_99481ede0a_147 = _roots.bind(_Cell(value_104.value))
                                        with _roots.heap.statement_context:
                                            value_149 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_151():
                                                        nonlocal local_t2p_l17178_4657c94b25_101
                                                        with _roots.heap.statement_context:
                                                            value_152 = local_t2p_l17177_9b4969df53_95.get()
                                                            _roots.operands[-1].append(value_152)
                                                            value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                                            _roots.operands[-1].append(value_153)
                                                            value_154 = _Cell(value_153)
                                                            _roots.operands[-1].append(value_154)
                                                            value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_154)
                                                    value_151()
                                                except _Thrown as value_150:
                                                    if value_150.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l17184_98c929a8e4_155 = _roots.bind(_Cell(value_150.value))
                                                    else:
                                                        raise
                                            except BaseException as value_150:
                                                value_149 = value_150
                                            if not isinstance(value_149, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_149):
                                                        pass
                                                except BaseException as value_150:
                                                    value_149 = value_150
                                            if value_149 is not None:
                                                raise value_149
                                        with _roots.heap.statement_context:
                                            value_157 = local_t2p_l17183_99481ede0a_147.get()
                                            _roots.operands[-1].append(value_157)
                                            value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                            _roots.operands[-1].append(value_158)
                                            raise _Thrown("_exception_37f69ecb266d05", value_158, True)
                                else:
                                    raise
                        except BaseException as value_104:
                            value_103 = value_104
                        if not isinstance(value_103, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_103):
                                    with _roots.heap.statement_context:
                                        value_159 = local_t2p_l17177_9b4969df53_95.get()
                                        _roots.operands[-1].append(value_159)
                                        value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                        _roots.operands[-1].append(value_160)
                                        value_161 = _Cell(value_160)
                                        _roots.operands[-1].append(value_161)
                                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_161)
                            except BaseException as value_104:
                                value_103 = value_104
                        if value_103 is not None:
                            raise value_103
            with _roots.heap.statement_context:
                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_163)
                raise _Return(value_163)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_ab04eca356 = False
def fn_packages_client_ui_primitives_src_StateD_ab04eca356(state, local_t2p_l17185_0d44ae8fa7_0, local_t2p_l17186_bd922ece91_1, local_t2p_l17187_a2e5d5180d_2, local_t2p_l17188_a96c027c58_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_ab04eca356"
    global _linked_fn_packages_client_ui_primitives_src_StateD_ab04eca356, unit_054bbff41b18, unit_232313f05355, unit_28ecc144d439, unit_51fda80c043a, unit_5802a2340d8b, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8b67329c2df2, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_efc8b2d32c4d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_StateD_ab04eca356:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.ui_primitives.src import StateDot_module_ab49910b36 as unit_28ecc144d439
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_clsx.units.dist import clsx_08fd0e77b1 as unit_5802a2340d8b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_StateD_ab04eca356 = True
    with state._heap.frame(state, (local_t2p_l17185_0d44ae8fa7_0, local_t2p_l17186_bd922ece91_1, local_t2p_l17187_a2e5d5180d_2, local_t2p_l17188_a96c027c58_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17188_a96c027c58_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l17189_436d2f063b_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l17189_436d2f063b_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("state")
                _roots.operands[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l17190_4f5a41ad44_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l17189_436d2f063b_8.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("size")
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l17191_0efff39ca0_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l17189_436d2f063b_8.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("className")
                _roots.operands[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_24, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l17192_a5b1d42f9b_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l17189_436d2f063b_8.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("appearance")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        local_t2p_l17193_f4f1520862_32 = _roots.bind(_Cell(value_32))
                    value_34 = local_t2p_l17193_f4f1520862_32.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._equal_37f69ecb266d05(value_35, value_36)
                    if value_37:
                        value_39 = "dot"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_39,))
                        _roots.operands[-1].append(value_40)
                        value_38 = value_40
                    else:
                        value_41 = local_t2p_l17193_f4f1520862_32.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        _roots.operands[-1].append(value_42)
                        value_38 = value_42
                    value_43 = _roots.keep(value_38)
                local_t2p_l17194_eb1a50c320_43 = _roots.bind(_Cell(value_43))
            with _roots.heap.statement_context:
                value_45 = _Cell("edge")
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(False)
                _roots.operands[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_45, value_46)
                _roots.operands[-1].append(value_47)
                local_t2p_l17195_83466776c6_47 = _roots.bind(_Cell(value_47))
            with _roots.heap.statement_context:
                value_49 = local_t2p_l17195_83466776c6_47.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = local_t2p_l17191_0efff39ca0_20.get()
                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                        local_t2p_l17196_b26599fbe5_52 = _roots.bind(_Cell(value_52))
                    finally:
                        _roots.heap.poll()
                    value_54 = local_t2p_l17196_b26599fbe5_52.get()
                    _roots.operands[-1].append(value_54)
                    value_55 = _storage._read_tag_37f69ecb266d05(value_54, _roots.operands[-1])
                    value_56 = value_55 == 0
                    value_57 = value_56
                    if not value_56:
                        value_58 = local_t2p_l17196_b26599fbe5_52.get()
                        _roots.operands[-1].append(value_58)
                        value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                        value_60 = value_59 == 1
                        value_57 = value_60
                    if value_57:
                        value_62 = local_t2p_l17190_4f5a41ad44_14.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = "ongoing"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_65,))
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_64, value_67)
                        value_69 = value_68
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_69,))
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_71)
                        if value_72:
                            value_74 = 14.0
                            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_74,))
                            _roots.operands[-1].append(value_75)
                            value_73 = value_75
                        else:
                            value_76 = 10.0
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_76,))
                            _roots.operands[-1].append(value_77)
                            value_73 = value_77
                        value_61 = value_73
                    else:
                        value_78 = local_t2p_l17196_b26599fbe5_52.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_61 = value_79
                    value_80 = _roots.keep(value_61)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_50, value_81)
            with _roots.heap.statement_context:
                value_83 = local_t2p_l17190_4f5a41ad44_14.get()
                _roots.operands[-1].append(value_83)
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = "ongoing"
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_86,))
                _roots.operands[-1].append(value_87)
                value_88 = _Cell(value_87)
                _roots.operands[-1].append(value_88)
                value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_85, value_88)
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_90,))
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_92)
                if value_93:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_94 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _roots.operands[-1].append(value_95)
                                value_96 = _Cell("__moduleExports")
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell("__moduleExports")
                                _roots.operands[-1].append(value_97)
                                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_95, value_96, value_97)
                                _roots.operands[-1].append(value_98)
                                local_t2p_l17197_b7dd6b99e8_98 = _roots.bind(_Cell(value_98))
                            with _roots.heap.statement_context:
                                value_100 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                _roots.operands[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell("jsx")
                                _roots.operands[-1].append(value_102)
                                value_103 = _Cell("react/jsx-runtime")
                                _roots.operands[-1].append(value_103)
                                value_104 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_101, value_102, value_103)
                                _roots.operands[-1].append(value_104)
                                local_t2p_l17198_52f31799c4_104 = _roots.bind(_Cell(value_104))
                            try:
                                value_106 = "svg"
                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_106,))
                                local_t2p_l17199_02d8c36119_107 = _roots.bind(_Cell(value_107))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_109)
                                local_t2p_l17200_ce5935448e_109 = _roots.bind(_Cell(value_109))
                            with _roots.heap.statement_context:
                                value_111 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_111)
                                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                _roots.operands[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                value_114 = _Cell("ref")
                                _roots.operands[-1].append(value_114)
                                value_115 = _Cell("packages_client_ui_primitives_src_StateDot_tsx:836")
                                _roots.operands[-1].append(value_115)
                                value_116 = _Cell("syncSpinner")
                                _roots.operands[-1].append(value_116)
                                value_117 = _Cell(1.0)
                                _roots.operands[-1].append(value_117)
                                value_118 = _Cell("")
                                _roots.operands[-1].append(value_118)
                                value_119 = _Cell(True)
                                _roots.operands[-1].append(value_119)
                                value_120 = _Cell(True)
                                _roots.operands[-1].append(value_120)
                                def value_121():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_packages_client_ui_primitives_src_StateD_7b4127a98c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_121()
                                    return _Function(fn_packages_client_ui_primitives_src_StateD_7b4127a98c, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_7b4127a98c), (state, ))
                                value_122 = _roots.keep(value_121())
                                value_123 = _Cell(value_122)
                                _roots.operands[-1].append(value_123)
                                value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_115, value_116, value_117, value_118, value_119, value_120, value_123)
                                _roots.operands[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _roots.operands[-1].append(value_125)
                                value_126 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_113, value_114, value_125)
                            with _roots.heap.statement_context:
                                value_127 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_127)
                                value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                _roots.operands[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _roots.operands[-1].append(value_129)
                                value_130 = _Cell("className")
                                _roots.operands[-1].append(value_130)
                                value_131 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                                _roots.operands[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _roots.operands[-1].append(value_132)
                                value_133 = _Cell("default")
                                _roots.operands[-1].append(value_133)
                                value_134 = _Cell("clsx")
                                _roots.operands[-1].append(value_134)
                                value_135 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_132, value_133, value_134)
                                _roots.operands[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _roots.operands[-1].append(value_136)
                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _roots.operands[-1].append(value_138)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_139 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                                        _roots.operands[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _roots.operands[-1].append(value_140)
                                        value_141 = _Cell("default")
                                        _roots.operands[-1].append(value_141)
                                        value_142 = _Cell("css")
                                        _roots.operands[-1].append(value_142)
                                        value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_140, value_141, value_142)
                                        _roots.operands[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _roots.operands[-1].append(value_144)
                                        value_145 = _Cell("spinner")
                                        _roots.operands[-1].append(value_145)
                                        value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_144, value_145)
                                        _roots.operands[-1].append(value_146)
                                        value_147 = _Cell(value_146)
                                        _roots.operands[-1].append(value_147)
                                        value_148 = local_t2p_l17192_a5b1d42f9b_26.get()
                                        _roots.operands[-1].append(value_148)
                                        value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                        _roots.operands[-1].append(value_149)
                                        value_150 = _Cell(value_149)
                                        _roots.operands[-1].append(value_150)
                                        value_151 = _roots.keep(_Vector([value_147, value_150], 2))
                                        local_t2p_l17201_a82efd513b_151 = _roots.bind(_Cell(value_151))
                                    value_153 = _roots.keep(local_t2p_l17201_a82efd513b_151)
                                    value_154 = _roots.keep(value_153)
                                value_155 = _Cell(value_154)
                                _roots.operands[-1].append(value_155)
                                value_156 = _Cell("clsx")
                                _roots.operands[-1].append(value_156)
                                value_157 = _Cell(True)
                                _roots.operands[-1].append(value_157)
                                value_158 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_136, value_138, value_155, value_156, value_157)
                                _roots.operands[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _roots.operands[-1].append(value_159)
                                value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_129, value_130, value_159)
                            with _roots.heap.statement_context:
                                value_161 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_161)
                                value_162 = _storage._copy_37f69ecb266d05(value_161, False)
                                _roots.operands[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _roots.operands[-1].append(value_163)
                                value_164 = _Cell("data-state")
                                _roots.operands[-1].append(value_164)
                                value_165 = _Cell("\"ongoing\"")
                                _roots.operands[-1].append(value_165)
                                value_166 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _roots.operands[-1].append(value_167)
                                value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_163, value_164, value_167)
                            with _roots.heap.statement_context:
                                value_169 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_169)
                                value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                                _roots.operands[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell("width")
                                _roots.operands[-1].append(value_172)
                                value_173 = local_t2p_l17195_83466776c6_47.get()
                                _roots.operands[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _roots.operands[-1].append(value_174)
                                value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_174)
                                _roots.operands[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _roots.operands[-1].append(value_176)
                                value_177 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_171, value_172, value_176)
                            with _roots.heap.statement_context:
                                value_178 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_178)
                                value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                                _roots.operands[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _roots.operands[-1].append(value_180)
                                value_181 = _Cell("height")
                                _roots.operands[-1].append(value_181)
                                value_182 = local_t2p_l17195_83466776c6_47.get()
                                _roots.operands[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _roots.operands[-1].append(value_183)
                                value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_183)
                                _roots.operands[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _roots.operands[-1].append(value_185)
                                value_186 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_180, value_181, value_185)
                            with _roots.heap.statement_context:
                                value_187 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_187)
                                value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                                _roots.operands[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _roots.operands[-1].append(value_189)
                                value_190 = _Cell("viewBox")
                                _roots.operands[-1].append(value_190)
                                value_191 = _Cell("\"0 0 24 24\"")
                                _roots.operands[-1].append(value_191)
                                value_192 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_191)
                                _roots.operands[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _roots.operands[-1].append(value_193)
                                value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_189, value_190, value_193)
                            with _roots.heap.statement_context:
                                value_195 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_195)
                                value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                                _roots.operands[-1].append(value_196)
                                value_197 = _Cell(value_196)
                                _roots.operands[-1].append(value_197)
                                value_198 = _Cell("aria-hidden")
                                _roots.operands[-1].append(value_198)
                                value_199 = _Cell("\"true\"")
                                _roots.operands[-1].append(value_199)
                                value_200 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_199)
                                _roots.operands[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _roots.operands[-1].append(value_201)
                                value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_197, value_198, value_201)
                            try:
                                value_203 = _Vector([], 0)
                                local_t2p_l17202_b7b27a81f8_203 = _roots.bind(_Cell(value_203))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_205 = _roots.keep(local_t2p_l17202_b7b27a81f8_203)
                                value_206 = _Cell(value_205)
                                _roots.operands[-1].append(value_206)
                                value_207 = _Cell("\n        ")
                                _roots.operands[-1].append(value_207)
                                value_208 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_206, value_207)
                            with _roots.heap.statement_context:
                                value_209 = local_t2p_l17202_b7b27a81f8_203.get()
                                _roots.operands[-1].append(value_209)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_210 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                        _roots.operands[-1].append(value_210)
                                        value_211 = _Cell(value_210)
                                        _roots.operands[-1].append(value_211)
                                        value_212 = _Cell("__moduleExports")
                                        _roots.operands[-1].append(value_212)
                                        value_213 = _Cell("__moduleExports")
                                        _roots.operands[-1].append(value_213)
                                        value_214 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_211, value_212, value_213)
                                        _roots.operands[-1].append(value_214)
                                        local_t2p_l17203_6ecb41a5bb_214 = _roots.bind(_Cell(value_214))
                                    with _roots.heap.statement_context:
                                        value_216 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                        _roots.operands[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _roots.operands[-1].append(value_217)
                                        value_218 = _Cell("jsxs")
                                        _roots.operands[-1].append(value_218)
                                        value_219 = _Cell("react/jsx-runtime")
                                        _roots.operands[-1].append(value_219)
                                        value_220 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_217, value_218, value_219)
                                        _roots.operands[-1].append(value_220)
                                        local_t2p_l17204_c9e17969ba_220 = _roots.bind(_Cell(value_220))
                                    try:
                                        value_222 = "g"
                                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_222,))
                                        local_t2p_l17205_2aab23d1fd_223 = _roots.bind(_Cell(value_223))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_225 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_225)
                                        local_t2p_l17206_760f90703c_225 = _roots.bind(_Cell(value_225))
                                    with _roots.heap.statement_context:
                                        value_227 = local_t2p_l17206_760f90703c_225.get()
                                        _roots.operands[-1].append(value_227)
                                        value_228 = _storage._copy_37f69ecb266d05(value_227, False)
                                        _roots.operands[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _roots.operands[-1].append(value_229)
                                        value_230 = _Cell("className")
                                        _roots.operands[-1].append(value_230)
                                        value_231 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                                        _roots.operands[-1].append(value_231)
                                        value_232 = _Cell(value_231)
                                        _roots.operands[-1].append(value_232)
                                        value_233 = _Cell("default")
                                        _roots.operands[-1].append(value_233)
                                        value_234 = _Cell("css")
                                        _roots.operands[-1].append(value_234)
                                        value_235 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_232, value_233, value_234)
                                        _roots.operands[-1].append(value_235)
                                        value_236 = _Cell(value_235)
                                        _roots.operands[-1].append(value_236)
                                        value_237 = _Cell("spinnerMotion")
                                        _roots.operands[-1].append(value_237)
                                        value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_236, value_237)
                                        _roots.operands[-1].append(value_238)
                                        value_239 = _Cell(value_238)
                                        _roots.operands[-1].append(value_239)
                                        value_240 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_229, value_230, value_239)
                                    try:
                                        value_241 = _Vector([], 0)
                                        local_t2p_l17207_6942e7e873_241 = _roots.bind(_Cell(value_241))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_243 = _roots.keep(local_t2p_l17207_6942e7e873_241)
                                        value_244 = _Cell(value_243)
                                        _roots.operands[-1].append(value_244)
                                        value_245 = _Cell("\n          ")
                                        _roots.operands[-1].append(value_245)
                                        value_246 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_244, value_245)
                                    with _roots.heap.statement_context:
                                        value_247 = local_t2p_l17207_6942e7e873_241.get()
                                        _roots.operands[-1].append(value_247)
                                        def value_248():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_249 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                                    _roots.operands[-1].append(value_249)
                                                    value_250 = _Cell(value_249)
                                                    _roots.operands[-1].append(value_250)
                                                    value_251 = _Cell("__moduleExports")
                                                    _roots.operands[-1].append(value_251)
                                                    value_252 = _Cell("__moduleExports")
                                                    _roots.operands[-1].append(value_252)
                                                    value_253 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_250, value_251, value_252)
                                                    _roots.operands[-1].append(value_253)
                                                    local_t2p_l17208_b88081f6d1_253 = _roots.bind(_Cell(value_253))
                                                with _roots.heap.statement_context:
                                                    value_255 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                                    _roots.operands[-1].append(value_255)
                                                    value_256 = _Cell(value_255)
                                                    _roots.operands[-1].append(value_256)
                                                    value_257 = _Cell("jsx")
                                                    _roots.operands[-1].append(value_257)
                                                    value_258 = _Cell("react/jsx-runtime")
                                                    _roots.operands[-1].append(value_258)
                                                    value_259 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_256, value_257, value_258)
                                                    _roots.operands[-1].append(value_259)
                                                    local_t2p_l17209_8b209ddb25_259 = _roots.bind(_Cell(value_259))
                                                try:
                                                    value_261 = "circle"
                                                    value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_261,))
                                                    local_t2p_l17210_9841d55f82_262 = _roots.bind(_Cell(value_262))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_264 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                    _roots.operands[-1].append(value_264)
                                                    local_t2p_l17211_1a65f9afca_264 = _roots.bind(_Cell(value_264))
                                                with _roots.heap.statement_context:
                                                    value_266 = local_t2p_l17211_1a65f9afca_264.get()
                                                    _roots.operands[-1].append(value_266)
                                                    value_267 = _storage._copy_37f69ecb266d05(value_266, False)
                                                    _roots.operands[-1].append(value_267)
                                                    value_268 = _Cell(value_267)
                                                    _roots.operands[-1].append(value_268)
                                                    value_269 = _Cell("className")
                                                    _roots.operands[-1].append(value_269)
                                                    value_270 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                                                    _roots.operands[-1].append(value_270)
                                                    value_271 = _Cell(value_270)
                                                    _roots.operands[-1].append(value_271)
                                                    value_272 = _Cell("default")
                                                    _roots.operands[-1].append(value_272)
                                                    value_273 = _Cell("css")
                                                    _roots.operands[-1].append(value_273)
                                                    value_274 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_271, value_272, value_273)
                                                    _roots.operands[-1].append(value_274)
                                                    value_275 = _Cell(value_274)
                                                    _roots.operands[-1].append(value_275)
                                                    value_276 = _Cell("spinnerTrack")
                                                    _roots.operands[-1].append(value_276)
                                                    value_277 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_275, value_276)
                                                    _roots.operands[-1].append(value_277)
                                                    value_278 = _Cell(value_277)
                                                    _roots.operands[-1].append(value_278)
                                                    value_279 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_268, value_269, value_278)
                                                with _roots.heap.statement_context:
                                                    value_280 = local_t2p_l17211_1a65f9afca_264.get()
                                                    _roots.operands[-1].append(value_280)
                                                    value_281 = _storage._copy_37f69ecb266d05(value_280, False)
                                                    _roots.operands[-1].append(value_281)
                                                    value_282 = _Cell(value_281)
                                                    _roots.operands[-1].append(value_282)
                                                    value_283 = _Cell("cx")
                                                    _roots.operands[-1].append(value_283)
                                                    value_284 = _Cell("\"12\"")
                                                    _roots.operands[-1].append(value_284)
                                                    value_285 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_284)
                                                    _roots.operands[-1].append(value_285)
                                                    value_286 = _Cell(value_285)
                                                    _roots.operands[-1].append(value_286)
                                                    value_287 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_282, value_283, value_286)
                                                with _roots.heap.statement_context:
                                                    value_288 = local_t2p_l17211_1a65f9afca_264.get()
                                                    _roots.operands[-1].append(value_288)
                                                    value_289 = _storage._copy_37f69ecb266d05(value_288, False)
                                                    _roots.operands[-1].append(value_289)
                                                    value_290 = _Cell(value_289)
                                                    _roots.operands[-1].append(value_290)
                                                    value_291 = _Cell("cy")
                                                    _roots.operands[-1].append(value_291)
                                                    value_292 = _Cell("\"12\"")
                                                    _roots.operands[-1].append(value_292)
                                                    value_293 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_292)
                                                    _roots.operands[-1].append(value_293)
                                                    value_294 = _Cell(value_293)
                                                    _roots.operands[-1].append(value_294)
                                                    value_295 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_290, value_291, value_294)
                                                with _roots.heap.statement_context:
                                                    value_296 = local_t2p_l17211_1a65f9afca_264.get()
                                                    _roots.operands[-1].append(value_296)
                                                    value_297 = _storage._copy_37f69ecb266d05(value_296, False)
                                                    _roots.operands[-1].append(value_297)
                                                    value_298 = _Cell(value_297)
                                                    _roots.operands[-1].append(value_298)
                                                    value_299 = _Cell("r")
                                                    _roots.operands[-1].append(value_299)
                                                    value_300 = _Cell("\"9.5\"")
                                                    _roots.operands[-1].append(value_300)
                                                    value_301 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_300)
                                                    _roots.operands[-1].append(value_301)
                                                    value_302 = _Cell(value_301)
                                                    _roots.operands[-1].append(value_302)
                                                    value_303 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_298, value_299, value_302)
                                                try:
                                                    value_304 = _Vector([], 0)
                                                    local_t2p_l17212_80c3dcd824_304 = _roots.bind(_Cell(value_304))
                                                finally:
                                                    _roots.heap.poll()
                                                value_306 = local_t2p_l17209_8b209ddb25_259.get()
                                                _roots.operands[-1].append(value_306)
                                                value_307 = _storage._copy_37f69ecb266d05(value_306, False)
                                                _roots.operands[-1].append(value_307)
                                                value_308 = _Cell(value_307)
                                                _roots.operands[-1].append(value_308)
                                                value_309 = local_t2p_l17208_b88081f6d1_253.get()
                                                _roots.operands[-1].append(value_309)
                                                value_310 = _storage._copy_37f69ecb266d05(value_309, False)
                                                _roots.operands[-1].append(value_310)
                                                value_311 = _Cell(value_310)
                                                _roots.operands[-1].append(value_311)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_312 = local_t2p_l17210_9841d55f82_262.get()
                                                        value_313 = _storage._copy_37f69ecb266d05(value_312, False)
                                                        value_314 = _Cell(value_313)
                                                        value_315 = local_t2p_l17211_1a65f9afca_264.get()
                                                        value_316 = _storage._copy_37f69ecb266d05(value_315, False)
                                                        value_317 = _Cell(value_316)
                                                        value_318 = _Vector([value_314, value_317], 2)
                                                        local_t2p_l17213_b00b2cdaf8_318 = _roots.bind(_Cell(value_318))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_320 = _roots.keep(local_t2p_l17213_b00b2cdaf8_318)
                                                    value_321 = _roots.keep(value_320)
                                                value_322 = _Cell(value_321)
                                                _roots.operands[-1].append(value_322)
                                                value_323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_308, value_311, value_322)
                                                _roots.operands[-1].append(value_323)
                                                value_324 = _roots.keep(value_323)
                                            return value_324
                                        value_325 = _roots.keep(value_248())
                                        value_326 = _roots.keep(value_247.capacity)
                                        try:
                                            value_247.cells.append(_Cell(value_325))
                                            value_327 = _roots.keep(len(value_247.cells))
                                            value_247.capacity = value_326 if value_327 <= value_326 else max(value_327, max(1, value_326 * 2))
                                            if value_247.capacity != value_326:
                                                value_247.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_328 = _roots.keep(local_t2p_l17207_6942e7e873_241)
                                        value_329 = _Cell(value_328)
                                        _roots.operands[-1].append(value_329)
                                        value_330 = _Cell("\n          ")
                                        _roots.operands[-1].append(value_330)
                                        value_331 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_329, value_330)
                                    with _roots.heap.statement_context:
                                        value_332 = local_t2p_l17207_6942e7e873_241.get()
                                        _roots.operands[-1].append(value_332)
                                        def value_333():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_334 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                                    _roots.operands[-1].append(value_334)
                                                    value_335 = _Cell(value_334)
                                                    _roots.operands[-1].append(value_335)
                                                    value_336 = _Cell("__moduleExports")
                                                    _roots.operands[-1].append(value_336)
                                                    value_337 = _Cell("__moduleExports")
                                                    _roots.operands[-1].append(value_337)
                                                    value_338 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_335, value_336, value_337)
                                                    _roots.operands[-1].append(value_338)
                                                    local_t2p_l17214_8f2fe11237_338 = _roots.bind(_Cell(value_338))
                                                with _roots.heap.statement_context:
                                                    value_340 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                                    _roots.operands[-1].append(value_340)
                                                    value_341 = _Cell(value_340)
                                                    _roots.operands[-1].append(value_341)
                                                    value_342 = _Cell("jsx")
                                                    _roots.operands[-1].append(value_342)
                                                    value_343 = _Cell("react/jsx-runtime")
                                                    _roots.operands[-1].append(value_343)
                                                    value_344 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_341, value_342, value_343)
                                                    _roots.operands[-1].append(value_344)
                                                    local_t2p_l17215_268a9e92f9_344 = _roots.bind(_Cell(value_344))
                                                try:
                                                    value_346 = "circle"
                                                    value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_346,))
                                                    local_t2p_l17216_dd72804f23_347 = _roots.bind(_Cell(value_347))
                                                finally:
                                                    _roots.heap.poll()
                                                with _roots.heap.statement_context:
                                                    value_349 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                                    _roots.operands[-1].append(value_349)
                                                    local_t2p_l17217_aadba5052b_349 = _roots.bind(_Cell(value_349))
                                                with _roots.heap.statement_context:
                                                    value_351 = local_t2p_l17217_aadba5052b_349.get()
                                                    _roots.operands[-1].append(value_351)
                                                    value_352 = _storage._copy_37f69ecb266d05(value_351, False)
                                                    _roots.operands[-1].append(value_352)
                                                    value_353 = _Cell(value_352)
                                                    _roots.operands[-1].append(value_353)
                                                    value_354 = _Cell("className")
                                                    _roots.operands[-1].append(value_354)
                                                    value_355 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                                                    _roots.operands[-1].append(value_355)
                                                    value_356 = _Cell(value_355)
                                                    _roots.operands[-1].append(value_356)
                                                    value_357 = _Cell("default")
                                                    _roots.operands[-1].append(value_357)
                                                    value_358 = _Cell("css")
                                                    _roots.operands[-1].append(value_358)
                                                    value_359 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_356, value_357, value_358)
                                                    _roots.operands[-1].append(value_359)
                                                    value_360 = _Cell(value_359)
                                                    _roots.operands[-1].append(value_360)
                                                    value_361 = _Cell("spinnerArc")
                                                    _roots.operands[-1].append(value_361)
                                                    value_362 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_360, value_361)
                                                    _roots.operands[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _roots.operands[-1].append(value_363)
                                                    value_364 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_353, value_354, value_363)
                                                with _roots.heap.statement_context:
                                                    value_365 = local_t2p_l17217_aadba5052b_349.get()
                                                    _roots.operands[-1].append(value_365)
                                                    value_366 = _storage._copy_37f69ecb266d05(value_365, False)
                                                    _roots.operands[-1].append(value_366)
                                                    value_367 = _Cell(value_366)
                                                    _roots.operands[-1].append(value_367)
                                                    value_368 = _Cell("cx")
                                                    _roots.operands[-1].append(value_368)
                                                    value_369 = _Cell("\"12\"")
                                                    _roots.operands[-1].append(value_369)
                                                    value_370 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_369)
                                                    _roots.operands[-1].append(value_370)
                                                    value_371 = _Cell(value_370)
                                                    _roots.operands[-1].append(value_371)
                                                    value_372 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_367, value_368, value_371)
                                                with _roots.heap.statement_context:
                                                    value_373 = local_t2p_l17217_aadba5052b_349.get()
                                                    _roots.operands[-1].append(value_373)
                                                    value_374 = _storage._copy_37f69ecb266d05(value_373, False)
                                                    _roots.operands[-1].append(value_374)
                                                    value_375 = _Cell(value_374)
                                                    _roots.operands[-1].append(value_375)
                                                    value_376 = _Cell("cy")
                                                    _roots.operands[-1].append(value_376)
                                                    value_377 = _Cell("\"12\"")
                                                    _roots.operands[-1].append(value_377)
                                                    value_378 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_377)
                                                    _roots.operands[-1].append(value_378)
                                                    value_379 = _Cell(value_378)
                                                    _roots.operands[-1].append(value_379)
                                                    value_380 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_375, value_376, value_379)
                                                with _roots.heap.statement_context:
                                                    value_381 = local_t2p_l17217_aadba5052b_349.get()
                                                    _roots.operands[-1].append(value_381)
                                                    value_382 = _storage._copy_37f69ecb266d05(value_381, False)
                                                    _roots.operands[-1].append(value_382)
                                                    value_383 = _Cell(value_382)
                                                    _roots.operands[-1].append(value_383)
                                                    value_384 = _Cell("r")
                                                    _roots.operands[-1].append(value_384)
                                                    value_385 = _Cell("\"9.5\"")
                                                    _roots.operands[-1].append(value_385)
                                                    value_386 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_385)
                                                    _roots.operands[-1].append(value_386)
                                                    value_387 = _Cell(value_386)
                                                    _roots.operands[-1].append(value_387)
                                                    value_388 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_383, value_384, value_387)
                                                try:
                                                    value_389 = _Vector([], 0)
                                                    local_t2p_l17218_2eaca49c6f_389 = _roots.bind(_Cell(value_389))
                                                finally:
                                                    _roots.heap.poll()
                                                value_391 = local_t2p_l17215_268a9e92f9_344.get()
                                                _roots.operands[-1].append(value_391)
                                                value_392 = _storage._copy_37f69ecb266d05(value_391, False)
                                                _roots.operands[-1].append(value_392)
                                                value_393 = _Cell(value_392)
                                                _roots.operands[-1].append(value_393)
                                                value_394 = local_t2p_l17214_8f2fe11237_338.get()
                                                _roots.operands[-1].append(value_394)
                                                value_395 = _storage._copy_37f69ecb266d05(value_394, False)
                                                _roots.operands[-1].append(value_395)
                                                value_396 = _Cell(value_395)
                                                _roots.operands[-1].append(value_396)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_397 = local_t2p_l17216_dd72804f23_347.get()
                                                        value_398 = _storage._copy_37f69ecb266d05(value_397, False)
                                                        value_399 = _Cell(value_398)
                                                        value_400 = local_t2p_l17217_aadba5052b_349.get()
                                                        value_401 = _storage._copy_37f69ecb266d05(value_400, False)
                                                        value_402 = _Cell(value_401)
                                                        value_403 = _Vector([value_399, value_402], 2)
                                                        local_t2p_l17219_fb68a6e545_403 = _roots.bind(_Cell(value_403))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_405 = _roots.keep(local_t2p_l17219_fb68a6e545_403)
                                                    value_406 = _roots.keep(value_405)
                                                value_407 = _Cell(value_406)
                                                _roots.operands[-1].append(value_407)
                                                value_408 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_393, value_396, value_407)
                                                _roots.operands[-1].append(value_408)
                                                value_409 = _roots.keep(value_408)
                                            return value_409
                                        value_410 = _roots.keep(value_333())
                                        value_411 = _roots.keep(value_332.capacity)
                                        try:
                                            value_332.cells.append(_Cell(value_410))
                                            value_412 = _roots.keep(len(value_332.cells))
                                            value_332.capacity = value_411 if value_412 <= value_411 else max(value_412, max(1, value_411 * 2))
                                            if value_332.capacity != value_411:
                                                value_332.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_413 = _roots.keep(local_t2p_l17207_6942e7e873_241)
                                        value_414 = _Cell(value_413)
                                        _roots.operands[-1].append(value_414)
                                        value_415 = _Cell("\n        ")
                                        _roots.operands[-1].append(value_415)
                                        value_416 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_414, value_415)
                                    with _roots.heap.statement_context:
                                        value_417 = local_t2p_l17206_760f90703c_225.get()
                                        _roots.operands[-1].append(value_417)
                                        value_418 = _storage._copy_37f69ecb266d05(value_417, False)
                                        _roots.operands[-1].append(value_418)
                                        value_419 = _Cell(value_418)
                                        _roots.operands[-1].append(value_419)
                                        value_420 = _Cell("children")
                                        _roots.operands[-1].append(value_420)
                                        value_421 = _roots.keep(local_t2p_l17207_6942e7e873_241)
                                        value_422 = _Cell(value_421)
                                        _roots.operands[-1].append(value_422)
                                        value_423 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_422)
                                        _roots.operands[-1].append(value_423)
                                        value_424 = _Cell(value_423)
                                        _roots.operands[-1].append(value_424)
                                        value_425 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_419, value_420, value_424)
                                    value_426 = local_t2p_l17204_c9e17969ba_220.get()
                                    _roots.operands[-1].append(value_426)
                                    value_427 = _storage._copy_37f69ecb266d05(value_426, False)
                                    _roots.operands[-1].append(value_427)
                                    value_428 = _Cell(value_427)
                                    _roots.operands[-1].append(value_428)
                                    value_429 = local_t2p_l17203_6ecb41a5bb_214.get()
                                    _roots.operands[-1].append(value_429)
                                    value_430 = _storage._copy_37f69ecb266d05(value_429, False)
                                    _roots.operands[-1].append(value_430)
                                    value_431 = _Cell(value_430)
                                    _roots.operands[-1].append(value_431)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_432 = local_t2p_l17205_2aab23d1fd_223.get()
                                            value_433 = _storage._copy_37f69ecb266d05(value_432, False)
                                            value_434 = _Cell(value_433)
                                            value_435 = local_t2p_l17206_760f90703c_225.get()
                                            value_436 = _storage._copy_37f69ecb266d05(value_435, False)
                                            value_437 = _Cell(value_436)
                                            value_438 = _Vector([value_434, value_437], 2)
                                            local_t2p_l17220_7b6252ee12_438 = _roots.bind(_Cell(value_438))
                                        finally:
                                            _roots.heap.poll()
                                        value_440 = _roots.keep(local_t2p_l17220_7b6252ee12_438)
                                        value_441 = _roots.keep(value_440)
                                    value_442 = _Cell(value_441)
                                    _roots.operands[-1].append(value_442)
                                    value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_428, value_431, value_442)
                                    _roots.operands[-1].append(value_443)
                                    value_444 = _roots.keep(value_443)
                                value_445 = _roots.keep(value_209.capacity)
                                try:
                                    value_209.cells.append(_Cell(value_444))
                                    value_446 = _roots.keep(len(value_209.cells))
                                    value_209.capacity = value_445 if value_446 <= value_445 else max(value_446, max(1, value_445 * 2))
                                    if value_209.capacity != value_445:
                                        value_209.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            with _roots.heap.statement_context:
                                value_447 = _roots.keep(local_t2p_l17202_b7b27a81f8_203)
                                value_448 = _Cell(value_447)
                                _roots.operands[-1].append(value_448)
                                value_449 = _Cell("\n      ")
                                _roots.operands[-1].append(value_449)
                                value_450 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_448, value_449)
                            with _roots.heap.statement_context:
                                value_451 = local_t2p_l17200_ce5935448e_109.get()
                                _roots.operands[-1].append(value_451)
                                value_452 = _storage._copy_37f69ecb266d05(value_451, False)
                                _roots.operands[-1].append(value_452)
                                value_453 = _Cell(value_452)
                                _roots.operands[-1].append(value_453)
                                value_454 = _Cell("children")
                                _roots.operands[-1].append(value_454)
                                value_455 = local_t2p_l17202_b7b27a81f8_203.get()
                                _roots.operands[-1].append(value_455)
                                if 0 < 0 or 0 >= len(value_455.cells):
                                    raise PortableFault(1, None)
                                value_456 = value_455.cells[0].get()
                                _roots.operands[-1].append(value_456)
                                value_457 = _storage._copy_37f69ecb266d05(value_456, False)
                                _roots.operands[-1].append(value_457)
                                value_458 = _Cell(value_457)
                                _roots.operands[-1].append(value_458)
                                value_459 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_453, value_454, value_458)
                            value_460 = local_t2p_l17198_52f31799c4_104.get()
                            _roots.operands[-1].append(value_460)
                            value_461 = _storage._copy_37f69ecb266d05(value_460, False)
                            _roots.operands[-1].append(value_461)
                            value_462 = _Cell(value_461)
                            _roots.operands[-1].append(value_462)
                            value_463 = local_t2p_l17197_b7dd6b99e8_98.get()
                            _roots.operands[-1].append(value_463)
                            value_464 = _storage._copy_37f69ecb266d05(value_463, False)
                            _roots.operands[-1].append(value_464)
                            value_465 = _Cell(value_464)
                            _roots.operands[-1].append(value_465)
                            with _roots.heap.scope_context:
                                try:
                                    value_466 = local_t2p_l17199_02d8c36119_107.get()
                                    value_467 = _storage._copy_37f69ecb266d05(value_466, False)
                                    value_468 = _Cell(value_467)
                                    value_469 = local_t2p_l17200_ce5935448e_109.get()
                                    value_470 = _storage._copy_37f69ecb266d05(value_469, False)
                                    value_471 = _Cell(value_470)
                                    value_472 = _Vector([value_468, value_471], 2)
                                    local_t2p_l17221_76f081f0e0_472 = _roots.bind(_Cell(value_472))
                                finally:
                                    _roots.heap.poll()
                                value_474 = _roots.keep(local_t2p_l17221_76f081f0e0_472)
                                value_475 = _roots.keep(value_474)
                            value_476 = _Cell(value_475)
                            _roots.operands[-1].append(value_476)
                            value_477 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_462, value_465, value_476)
                            _roots.operands[-1].append(value_477)
                            value_478 = _roots.keep(value_477)
                        _roots.operands[0].append(value_478)
                        return value_478
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_479 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                        _roots.operands[-1].append(value_479)
                        value_480 = _Cell(value_479)
                        _roots.operands[-1].append(value_480)
                        value_481 = _Cell("__moduleExports")
                        _roots.operands[-1].append(value_481)
                        value_482 = _Cell("__moduleExports")
                        _roots.operands[-1].append(value_482)
                        value_483 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_480, value_481, value_482)
                        _roots.operands[-1].append(value_483)
                        local_t2p_l17222_1d1e05f4fe_483 = _roots.bind(_Cell(value_483))
                    with _roots.heap.statement_context:
                        value_485 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                        _roots.operands[-1].append(value_485)
                        value_486 = _Cell(value_485)
                        _roots.operands[-1].append(value_486)
                        value_487 = _Cell("jsx")
                        _roots.operands[-1].append(value_487)
                        value_488 = _Cell("react/jsx-runtime")
                        _roots.operands[-1].append(value_488)
                        value_489 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_486, value_487, value_488)
                        _roots.operands[-1].append(value_489)
                        local_t2p_l17223_eb4bed534e_489 = _roots.bind(_Cell(value_489))
                    try:
                        value_491 = "span"
                        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_491,))
                        local_t2p_l17224_e340c8a4e0_492 = _roots.bind(_Cell(value_492))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_494 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_494)
                        local_t2p_l17225_03ab978c73_494 = _roots.bind(_Cell(value_494))
                    with _roots.heap.statement_context:
                        value_496 = local_t2p_l17225_03ab978c73_494.get()
                        _roots.operands[-1].append(value_496)
                        value_497 = _storage._copy_37f69ecb266d05(value_496, False)
                        _roots.operands[-1].append(value_497)
                        value_498 = _Cell(value_497)
                        _roots.operands[-1].append(value_498)
                        value_499 = _Cell("className")
                        _roots.operands[-1].append(value_499)
                        value_500 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                        _roots.operands[-1].append(value_500)
                        value_501 = _Cell(value_500)
                        _roots.operands[-1].append(value_501)
                        value_502 = _Cell("default")
                        _roots.operands[-1].append(value_502)
                        value_503 = _Cell("clsx")
                        _roots.operands[-1].append(value_503)
                        value_504 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_501, value_502, value_503)
                        _roots.operands[-1].append(value_504)
                        value_505 = _Cell(value_504)
                        _roots.operands[-1].append(value_505)
                        value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_506)
                        value_507 = _Cell(value_506)
                        _roots.operands[-1].append(value_507)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_508 = local_t2p_l17194_eb1a50c320_43.get()
                                _roots.operands[-1].append(value_508)
                                value_509 = _storage._copy_37f69ecb266d05(value_508, False)
                                _roots.operands[-1].append(value_509)
                                value_510 = _Cell(value_509)
                                _roots.operands[-1].append(value_510)
                                value_511 = "step"
                                value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_511,))
                                _roots.operands[-1].append(value_512)
                                value_513 = _Cell(value_512)
                                _roots.operands[-1].append(value_513)
                                value_514 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_510, value_513)
                                value_515 = value_514
                                value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_515,))
                                _roots.operands[-1].append(value_516)
                                value_517 = _Cell(value_516)
                                _roots.operands[-1].append(value_517)
                                value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_517)
                                if value_518:
                                    value_520 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                                    _roots.operands[-1].append(value_520)
                                    value_521 = _Cell(value_520)
                                    _roots.operands[-1].append(value_521)
                                    value_522 = _Cell("default")
                                    _roots.operands[-1].append(value_522)
                                    value_523 = _Cell("css")
                                    _roots.operands[-1].append(value_523)
                                    value_524 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_521, value_522, value_523)
                                    _roots.operands[-1].append(value_524)
                                    value_525 = _Cell(value_524)
                                    _roots.operands[-1].append(value_525)
                                    value_526 = _Cell("step")
                                    _roots.operands[-1].append(value_526)
                                    value_527 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_525, value_526)
                                    _roots.operands[-1].append(value_527)
                                    value_519 = value_527
                                else:
                                    value_528 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                                    _roots.operands[-1].append(value_528)
                                    value_529 = _Cell(value_528)
                                    _roots.operands[-1].append(value_529)
                                    value_530 = _Cell("default")
                                    _roots.operands[-1].append(value_530)
                                    value_531 = _Cell("css")
                                    _roots.operands[-1].append(value_531)
                                    value_532 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_529, value_530, value_531)
                                    _roots.operands[-1].append(value_532)
                                    value_533 = _Cell(value_532)
                                    _roots.operands[-1].append(value_533)
                                    value_534 = _Cell("dot")
                                    _roots.operands[-1].append(value_534)
                                    value_535 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_533, value_534)
                                    _roots.operands[-1].append(value_535)
                                    value_519 = value_535
                                value_536 = _Cell(value_519)
                                _roots.operands[-1].append(value_536)
                                value_537 = local_t2p_l17192_a5b1d42f9b_26.get()
                                _roots.operands[-1].append(value_537)
                                value_538 = _storage._copy_37f69ecb266d05(value_537, False)
                                _roots.operands[-1].append(value_538)
                                value_539 = _Cell(value_538)
                                _roots.operands[-1].append(value_539)
                                value_540 = _roots.keep(_Vector([value_536, value_539], 2))
                                local_t2p_l17226_00f0e6b3ab_540 = _roots.bind(_Cell(value_540))
                            value_542 = _roots.keep(local_t2p_l17226_00f0e6b3ab_540)
                            value_543 = _roots.keep(value_542)
                        value_544 = _Cell(value_543)
                        _roots.operands[-1].append(value_544)
                        value_545 = _Cell("clsx")
                        _roots.operands[-1].append(value_545)
                        value_546 = _Cell(True)
                        _roots.operands[-1].append(value_546)
                        value_547 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_505, value_507, value_544, value_545, value_546)
                        _roots.operands[-1].append(value_547)
                        value_548 = _Cell(value_547)
                        _roots.operands[-1].append(value_548)
                        value_549 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_498, value_499, value_548)
                    with _roots.heap.statement_context:
                        value_550 = local_t2p_l17225_03ab978c73_494.get()
                        _roots.operands[-1].append(value_550)
                        value_551 = _storage._copy_37f69ecb266d05(value_550, False)
                        _roots.operands[-1].append(value_551)
                        value_552 = _Cell(value_551)
                        _roots.operands[-1].append(value_552)
                        value_553 = _Cell("data-state")
                        _roots.operands[-1].append(value_553)
                        value_554 = local_t2p_l17190_4f5a41ad44_14.get()
                        _roots.operands[-1].append(value_554)
                        value_555 = _storage._copy_37f69ecb266d05(value_554, False)
                        _roots.operands[-1].append(value_555)
                        value_556 = _Cell(value_555)
                        _roots.operands[-1].append(value_556)
                        value_557 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_552, value_553, value_556)
                    with _roots.heap.statement_context:
                        value_558 = local_t2p_l17225_03ab978c73_494.get()
                        _roots.operands[-1].append(value_558)
                        value_559 = _storage._copy_37f69ecb266d05(value_558, False)
                        _roots.operands[-1].append(value_559)
                        value_560 = _Cell(value_559)
                        _roots.operands[-1].append(value_560)
                        value_561 = _Cell("style")
                        _roots.operands[-1].append(value_561)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_562 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_562)
                                local_t2p_l17227_41208701a7_562 = _roots.bind(_Cell(value_562))
                            with _roots.heap.statement_context:
                                value_564 = local_t2p_l17227_41208701a7_562.get()
                                _roots.operands[-1].append(value_564)
                                value_565 = _storage._copy_37f69ecb266d05(value_564, False)
                                _roots.operands[-1].append(value_565)
                                value_566 = _Cell(value_565)
                                _roots.operands[-1].append(value_566)
                                value_567 = _Cell("width")
                                _roots.operands[-1].append(value_567)
                                value_568 = local_t2p_l17195_83466776c6_47.get()
                                _roots.operands[-1].append(value_568)
                                value_569 = _Cell(value_568)
                                _roots.operands[-1].append(value_569)
                                value_570 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_569)
                                _roots.operands[-1].append(value_570)
                                value_571 = _Cell(value_570)
                                _roots.operands[-1].append(value_571)
                                value_572 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_566, value_567, value_571)
                            with _roots.heap.statement_context:
                                value_573 = local_t2p_l17227_41208701a7_562.get()
                                _roots.operands[-1].append(value_573)
                                value_574 = _storage._copy_37f69ecb266d05(value_573, False)
                                _roots.operands[-1].append(value_574)
                                value_575 = _Cell(value_574)
                                _roots.operands[-1].append(value_575)
                                value_576 = _Cell("height")
                                _roots.operands[-1].append(value_576)
                                value_577 = local_t2p_l17195_83466776c6_47.get()
                                _roots.operands[-1].append(value_577)
                                value_578 = _Cell(value_577)
                                _roots.operands[-1].append(value_578)
                                value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_578)
                                _roots.operands[-1].append(value_579)
                                value_580 = _Cell(value_579)
                                _roots.operands[-1].append(value_580)
                                value_581 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_575, value_576, value_580)
                            value_582 = local_t2p_l17227_41208701a7_562.get()
                            _roots.operands[-1].append(value_582)
                            value_583 = _storage._copy_37f69ecb266d05(value_582, False)
                            _roots.operands[-1].append(value_583)
                            value_584 = _roots.keep(value_583)
                        value_585 = _Cell(value_584)
                        _roots.operands[-1].append(value_585)
                        value_586 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_560, value_561, value_585)
                    with _roots.heap.statement_context:
                        value_587 = local_t2p_l17225_03ab978c73_494.get()
                        _roots.operands[-1].append(value_587)
                        value_588 = _storage._copy_37f69ecb266d05(value_587, False)
                        _roots.operands[-1].append(value_588)
                        value_589 = _Cell(value_588)
                        _roots.operands[-1].append(value_589)
                        value_590 = _Cell("aria-hidden")
                        _roots.operands[-1].append(value_590)
                        value_591 = _Cell("\"true\"")
                        _roots.operands[-1].append(value_591)
                        value_592 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_591)
                        _roots.operands[-1].append(value_592)
                        value_593 = _Cell(value_592)
                        _roots.operands[-1].append(value_593)
                        value_594 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_589, value_590, value_593)
                    try:
                        value_595 = _Vector([], 0)
                        local_t2p_l17228_8bfcaf2fcf_595 = _roots.bind(_Cell(value_595))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_597 = local_t2p_l17228_8bfcaf2fcf_595.get()
                        _roots.operands[-1].append(value_597)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_598 = local_t2p_l17194_eb1a50c320_43.get()
                                        _roots.operands[-1].append(value_598)
                                        value_599 = _storage._copy_37f69ecb266d05(value_598, False)
                                        _roots.operands[-1].append(value_599)
                                        value_600 = _Cell(value_599)
                                        _roots.operands[-1].append(value_600)
                                        value_601 = "step"
                                        value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_601,))
                                        _roots.operands[-1].append(value_602)
                                        value_603 = _Cell(value_602)
                                        _roots.operands[-1].append(value_603)
                                        value_604 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_600, value_603)
                                        value_605 = value_604
                                        value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_605,))
                                        _roots.operands[-1].append(value_606)
                                        local_t2p_l17229_474c2e4f14_606 = _roots.bind(_Cell(value_606))
                                    value_608 = local_t2p_l17229_474c2e4f14_606.get()
                                    _roots.operands[-1].append(value_608)
                                    value_609 = _storage._copy_37f69ecb266d05(value_608, False)
                                    _roots.operands[-1].append(value_609)
                                    value_610 = _Cell(value_609)
                                    _roots.operands[-1].append(value_610)
                                    value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_610)
                                    if value_611:
                                        value_613 = local_t2p_l17190_4f5a41ad44_14.get()
                                        _roots.operands[-1].append(value_613)
                                        value_614 = _storage._copy_37f69ecb266d05(value_613, False)
                                        _roots.operands[-1].append(value_614)
                                        value_615 = _Cell(value_614)
                                        _roots.operands[-1].append(value_615)
                                        value_616 = "done"
                                        value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_616,))
                                        _roots.operands[-1].append(value_617)
                                        value_618 = _Cell(value_617)
                                        _roots.operands[-1].append(value_618)
                                        value_619 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_615, value_618)
                                        value_620 = value_619
                                        value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_620,))
                                        _roots.operands[-1].append(value_621)
                                        value_612 = value_621
                                    else:
                                        value_622 = local_t2p_l17229_474c2e4f14_606.get()
                                        _roots.operands[-1].append(value_622)
                                        value_623 = _storage._copy_37f69ecb266d05(value_622, False)
                                        _roots.operands[-1].append(value_623)
                                        value_612 = value_623
                                    value_624 = _roots.keep(value_612)
                                local_t2p_l17230_a23061a172_624 = _roots.bind(_Cell(value_624))
                            value_626 = local_t2p_l17230_a23061a172_624.get()
                            _roots.operands[-1].append(value_626)
                            value_627 = _storage._copy_37f69ecb266d05(value_626, False)
                            _roots.operands[-1].append(value_627)
                            value_628 = _Cell(value_627)
                            _roots.operands[-1].append(value_628)
                            value_629 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_628)
                            if value_629:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_631 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                        _roots.operands[-1].append(value_631)
                                        value_632 = _Cell(value_631)
                                        _roots.operands[-1].append(value_632)
                                        value_633 = _Cell("__moduleExports")
                                        _roots.operands[-1].append(value_633)
                                        value_634 = _Cell("__moduleExports")
                                        _roots.operands[-1].append(value_634)
                                        value_635 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_632, value_633, value_634)
                                        _roots.operands[-1].append(value_635)
                                        local_t2p_l17231_9b58b27953_635 = _roots.bind(_Cell(value_635))
                                    with _roots.heap.statement_context:
                                        value_637 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                                        _roots.operands[-1].append(value_637)
                                        value_638 = _Cell(value_637)
                                        _roots.operands[-1].append(value_638)
                                        value_639 = _Cell("jsx")
                                        _roots.operands[-1].append(value_639)
                                        value_640 = _Cell("react/jsx-runtime")
                                        _roots.operands[-1].append(value_640)
                                        value_641 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_638, value_639, value_640)
                                        _roots.operands[-1].append(value_641)
                                        local_t2p_l17232_3b96d59724_641 = _roots.bind(_Cell(value_641))
                                    with _roots.heap.statement_context:
                                        value_643 = state.global_packages_client_ui_primitives_src_icons__88fbf3299d.get()
                                        _roots.operands[-1].append(value_643)
                                        value_644 = _Cell(value_643)
                                        _roots.operands[-1].append(value_644)
                                        value_645 = _Cell("IconCheckOutlineRegular")
                                        _roots.operands[-1].append(value_645)
                                        value_646 = _Cell("IconCheckOutlineRegular")
                                        _roots.operands[-1].append(value_646)
                                        value_647 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_644, value_645, value_646)
                                        _roots.operands[-1].append(value_647)
                                        local_t2p_l17233_a0227557b6_647 = _roots.bind(_Cell(value_647))
                                    with _roots.heap.statement_context:
                                        value_649 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_649)
                                        local_t2p_l17234_ecfb624b42_649 = _roots.bind(_Cell(value_649))
                                    with _roots.heap.statement_context:
                                        value_651 = local_t2p_l17234_ecfb624b42_649.get()
                                        _roots.operands[-1].append(value_651)
                                        value_652 = _storage._copy_37f69ecb266d05(value_651, False)
                                        _roots.operands[-1].append(value_652)
                                        value_653 = _Cell(value_652)
                                        _roots.operands[-1].append(value_653)
                                        value_654 = _Cell("size")
                                        _roots.operands[-1].append(value_654)
                                        value_655 = local_t2p_l17195_83466776c6_47.get()
                                        _roots.operands[-1].append(value_655)
                                        value_656 = _Cell(value_655)
                                        _roots.operands[-1].append(value_656)
                                        value_657 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_656)
                                        _roots.operands[-1].append(value_657)
                                        value_658 = _Cell(value_657)
                                        _roots.operands[-1].append(value_658)
                                        value_659 = 2.0
                                        value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_659,))
                                        _roots.operands[-1].append(value_660)
                                        value_661 = _Cell(value_660)
                                        _roots.operands[-1].append(value_661)
                                        value_662 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6(state, value_658, value_661)
                                        _roots.operands[-1].append(value_662)
                                        value_663 = _Cell(value_662)
                                        _roots.operands[-1].append(value_663)
                                        value_664 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_653, value_654, value_663)
                                    try:
                                        value_665 = _Vector([], 0)
                                        local_t2p_l17235_aa5daf415a_665 = _roots.bind(_Cell(value_665))
                                    finally:
                                        _roots.heap.poll()
                                    value_667 = local_t2p_l17232_3b96d59724_641.get()
                                    _roots.operands[-1].append(value_667)
                                    value_668 = _storage._copy_37f69ecb266d05(value_667, False)
                                    _roots.operands[-1].append(value_668)
                                    value_669 = _Cell(value_668)
                                    _roots.operands[-1].append(value_669)
                                    value_670 = local_t2p_l17231_9b58b27953_635.get()
                                    _roots.operands[-1].append(value_670)
                                    value_671 = _storage._copy_37f69ecb266d05(value_670, False)
                                    _roots.operands[-1].append(value_671)
                                    value_672 = _Cell(value_671)
                                    _roots.operands[-1].append(value_672)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_673 = local_t2p_l17233_a0227557b6_647.get()
                                            value_674 = _storage._copy_37f69ecb266d05(value_673, False)
                                            value_675 = _Cell(value_674)
                                            value_676 = local_t2p_l17234_ecfb624b42_649.get()
                                            value_677 = _storage._copy_37f69ecb266d05(value_676, False)
                                            value_678 = _Cell(value_677)
                                            value_679 = _Vector([value_675, value_678], 2)
                                            local_t2p_l17236_aeed4bf4c1_679 = _roots.bind(_Cell(value_679))
                                        finally:
                                            _roots.heap.poll()
                                        value_681 = _roots.keep(local_t2p_l17236_aeed4bf4c1_679)
                                        value_682 = _roots.keep(value_681)
                                    value_683 = _Cell(value_682)
                                    _roots.operands[-1].append(value_683)
                                    value_684 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_669, value_672, value_683)
                                    _roots.operands[-1].append(value_684)
                                    value_685 = _roots.keep(value_684)
                                value_630 = value_685
                            else:
                                value_686 = local_t2p_l17230_a23061a172_624.get()
                                _roots.operands[-1].append(value_686)
                                value_687 = _storage._copy_37f69ecb266d05(value_686, False)
                                _roots.operands[-1].append(value_687)
                                value_630 = value_687
                            value_688 = _roots.keep(value_630)
                        value_689 = _roots.keep(value_597.capacity)
                        try:
                            value_597.cells.append(_Cell(value_688))
                            value_690 = _roots.keep(len(value_597.cells))
                            value_597.capacity = value_689 if value_690 <= value_689 else max(value_690, max(1, value_689 * 2))
                            if value_597.capacity != value_689:
                                value_597.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    with _roots.heap.statement_context:
                        value_691 = local_t2p_l17225_03ab978c73_494.get()
                        _roots.operands[-1].append(value_691)
                        value_692 = _storage._copy_37f69ecb266d05(value_691, False)
                        _roots.operands[-1].append(value_692)
                        value_693 = _Cell(value_692)
                        _roots.operands[-1].append(value_693)
                        value_694 = _Cell("children")
                        _roots.operands[-1].append(value_694)
                        value_695 = local_t2p_l17228_8bfcaf2fcf_595.get()
                        _roots.operands[-1].append(value_695)
                        if 0 < 0 or 0 >= len(value_695.cells):
                            raise PortableFault(1, None)
                        value_696 = value_695.cells[0].get()
                        _roots.operands[-1].append(value_696)
                        value_697 = _storage._copy_37f69ecb266d05(value_696, False)
                        _roots.operands[-1].append(value_697)
                        value_698 = _Cell(value_697)
                        _roots.operands[-1].append(value_698)
                        value_699 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_693, value_694, value_698)
                    value_700 = local_t2p_l17223_eb4bed534e_489.get()
                    _roots.operands[-1].append(value_700)
                    value_701 = _storage._copy_37f69ecb266d05(value_700, False)
                    _roots.operands[-1].append(value_701)
                    value_702 = _Cell(value_701)
                    _roots.operands[-1].append(value_702)
                    value_703 = local_t2p_l17222_1d1e05f4fe_483.get()
                    _roots.operands[-1].append(value_703)
                    value_704 = _storage._copy_37f69ecb266d05(value_703, False)
                    _roots.operands[-1].append(value_704)
                    value_705 = _Cell(value_704)
                    _roots.operands[-1].append(value_705)
                    with _roots.heap.scope_context:
                        try:
                            value_706 = local_t2p_l17224_e340c8a4e0_492.get()
                            value_707 = _storage._copy_37f69ecb266d05(value_706, False)
                            value_708 = _Cell(value_707)
                            value_709 = local_t2p_l17225_03ab978c73_494.get()
                            value_710 = _storage._copy_37f69ecb266d05(value_709, False)
                            value_711 = _Cell(value_710)
                            value_712 = _Vector([value_708, value_711], 2)
                            local_t2p_l17237_0435011175_712 = _roots.bind(_Cell(value_712))
                        finally:
                            _roots.heap.poll()
                        value_714 = _roots.keep(local_t2p_l17237_0435011175_712)
                        value_715 = _roots.keep(value_714)
                    value_716 = _Cell(value_715)
                    _roots.operands[-1].append(value_716)
                    value_717 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_702, value_705, value_716)
                    _roots.operands[-1].append(value_717)
                    value_718 = _roots.keep(value_717)
                _roots.operands[0].append(value_718)
                return value_718
            try:
                value_719 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_719)
                return value_719
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_StateD_8273b9acec(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_StateD_8273b9acec"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_cf3ebba890 = False
def fn_packages_client_ui_primitives_src_StateD_cf3ebba890(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_cf3ebba890"
    global _linked_fn_packages_client_ui_primitives_src_StateD_cf3ebba890, unit_054bbff41b18, unit_28ecc144d439, unit_5802a2340d8b, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_StateD_cf3ebba890:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        from harness._translated.units.packages.client.ui_primitives.src import StateDot_module_ab49910b36 as unit_28ecc144d439
        from pcc_npm_clsx.units.dist import clsx_08fd0e77b1 as unit_5802a2340d8b
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_StateD_cf3ebba890 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_packages_client_ui_primitives_src_icons__88fbf3299d.get()
                value_8 = _Cell(value_7)
                value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
                local_t2p_l17238_b50df6a58b_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            try:
                value_11 = local_t2p_l17238_b50df6a58b_9
                _roots.operands[0].append(value_11)
                return value_11
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_f030306f0b = False
def fn_packages_client_ui_primitives_src_StateD_f030306f0b(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_StateD_f030306f0b"
    global _linked_fn_packages_client_ui_primitives_src_StateD_f030306f0b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_StateD_f030306f0b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_StateD_f030306f0b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_e43e139733 = False
def fn_packages_client_ui_primitives_src_StateD_e43e139733(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_e43e139733"
    global _linked_fn_packages_client_ui_primitives_src_StateD_e43e139733, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_StateD_e43e139733:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_StateD_e43e139733 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("StateDot")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("StateDot_2008")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_203376e3d5(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_203376e3d5, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_203376e3d5), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l17239_3ffe961651_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = local_t2p_l17239_3ffe961651_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9 = False
def fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9"
    global _linked_fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("jsx")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_1e27cfcd02(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_1e27cfcd02, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_1e27cfcd02), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("jsxs")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("react/jsx-runtime")
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_1e27cfcd02(state)
                    def clone():
                        return value_10()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_1e27cfcd02, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_1e27cfcd02), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_8, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("default")
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("clsx")
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_3669a64736(state)
                    def clone():
                        return value_17()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_3669a64736, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_3669a64736), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_15, value_16, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("default")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("./StateDot.module.css")
                _roots.operands[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_82f036ecc9(state)
                    def clone():
                        return value_24()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_82f036ecc9, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_82f036ecc9), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_22, value_23, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("IconCheckOutlineRegular")
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("./icons/index.tsx")
                _roots.operands[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1(state)
                    def clone():
                        return value_31()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_29, value_30, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35], 5))
                local_t2p_l17240_249311167b_36 = _roots.bind(_Cell(value_36))
            try:
                value_38 = local_t2p_l17240_249311167b_36
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_1e27cfcd02 = False
def fn_packages_client_ui_primitives_src_StateD_1e27cfcd02(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_1e27cfcd02"
    global _linked_fn_packages_client_ui_primitives_src_StateD_1e27cfcd02, unit_054bbff41b18
    if not _linked_fn_packages_client_ui_primitives_src_StateD_1e27cfcd02:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        _linked_fn_packages_client_ui_primitives_src_StateD_1e27cfcd02 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_StateD_3669a64736 = False
def fn_packages_client_ui_primitives_src_StateD_3669a64736(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_3669a64736"
    global _linked_fn_packages_client_ui_primitives_src_StateD_3669a64736, unit_5802a2340d8b
    if not _linked_fn_packages_client_ui_primitives_src_StateD_3669a64736:
        from pcc_npm_clsx.units.dist import clsx_08fd0e77b1 as unit_5802a2340d8b
        _linked_fn_packages_client_ui_primitives_src_StateD_3669a64736 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_StateD_82f036ecc9 = False
def fn_packages_client_ui_primitives_src_StateD_82f036ecc9(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_82f036ecc9"
    global _linked_fn_packages_client_ui_primitives_src_StateD_82f036ecc9, unit_28ecc144d439
    if not _linked_fn_packages_client_ui_primitives_src_StateD_82f036ecc9:
        from harness._translated.units.packages.client.ui_primitives.src import StateDot_module_ab49910b36 as unit_28ecc144d439
        _linked_fn_packages_client_ui_primitives_src_StateD_82f036ecc9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1 = False
def fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1"
    global _linked_fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_StateD_30cbb7c3c1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__88fbf3299d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_StateD_f1a3146393 = False
def fn_packages_client_ui_primitives_src_StateD_f1a3146393(state, local_t2p_l17241_daa3765480_0, local_t2p_l17242_37acca38f8_1, local_t2p_l17243_d27eb5cd2a_2, local_t2p_l17244_8be5659405_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_f1a3146393"
    global _linked_fn_packages_client_ui_primitives_src_StateD_f1a3146393, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_StateD_f1a3146393:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_StateD_f1a3146393 = True
    with state._heap.frame(state, (local_t2p_l17241_daa3765480_0, local_t2p_l17242_37acca38f8_1, local_t2p_l17243_d27eb5cd2a_2, local_t2p_l17244_8be5659405_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17242_37acca38f8_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l17244_8be5659405_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l17241_daa3765480_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17244_8be5659405_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_StateD_0eb8e85144(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_26de7af9ea = False
def fn_packages_client_ui_primitives_src_StateD_26de7af9ea(state, local_t2p_l17245_0206f28964_0, local_t2p_l17246_6669324901_1, local_t2p_l17247_8b393ac773_2, local_t2p_l17248_95a54c41a2_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_26de7af9ea"
    global _linked_fn_packages_client_ui_primitives_src_StateD_26de7af9ea, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_StateD_26de7af9ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_StateD_26de7af9ea = True
    with state._heap.frame(state, (local_t2p_l17245_0206f28964_0, local_t2p_l17246_6669324901_1, local_t2p_l17247_8b393ac773_2, local_t2p_l17248_95a54c41a2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("packages_client_ui_primitives_src_StateDot_tsx:1159")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("pinSpinner")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(1.0)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_ui_primitives_src_StateD_f1a3146393(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_f1a3146393, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_f1a3146393), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l17245_0206f28964_0.get()
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l17249_de925abcd9_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l17249_de925abcd9_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("pinSpinner")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_17, value_25, value_26, value_27)
                _roots.operands[-1].append(value_28)
            try:
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_StateD_3f170dc864(state, local_t2p_l17250_3be1565b56_0, local_t2p_l17251_11c279765b_1, local_t2p_l17252_4ceebe7401_2, local_t2p_l17253_ca7a8da3ca_3, local_t2p_l17254_ac89d12eea_4):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_3f170dc864"
    with state._heap.frame(state, (local_t2p_l17250_3be1565b56_0, local_t2p_l17251_11c279765b_1, local_t2p_l17252_4ceebe7401_2, local_t2p_l17253_ca7a8da3ca_3, local_t2p_l17254_ac89d12eea_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l17250_3be1565b56_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l17254_ac89d12eea_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l17251_11c279765b_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l17252_4ceebe7401_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_packages_client_ui_primitives_src_StateD_26de7af9ea(state, value_8, value_10, value_13, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_7b4127a98c = False
def fn_packages_client_ui_primitives_src_StateD_7b4127a98c(state, local_t2p_l17255_ef04147711_0, local_t2p_l17256_9c5e117a6e_1, local_t2p_l17257_04f1ad803f_2, local_t2p_l17258_ccbb7949d1_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_7b4127a98c"
    global _linked_fn_packages_client_ui_primitives_src_StateD_7b4127a98c, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_StateD_7b4127a98c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_StateD_7b4127a98c = True
    with state._heap.frame(state, (local_t2p_l17255_ef04147711_0, local_t2p_l17256_9c5e117a6e_1, local_t2p_l17257_04f1ad803f_2, local_t2p_l17258_ccbb7949d1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17256_9c5e117a6e_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l17258_ccbb7949d1_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l17255_ef04147711_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17258_ccbb7949d1_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_StateD_1c58721b57(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_f77555d167 = False
def fn_packages_client_ui_primitives_src_StateD_f77555d167(state, local_t2p_l17259_200c1df7bb_0, local_t2p_l17260_990dc32740_1, local_t2p_l17261_36fdd4ff8e_2, local_t2p_l17262_a2c548ee95_3):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_f77555d167"
    global _linked_fn_packages_client_ui_primitives_src_StateD_f77555d167, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_StateD_f77555d167:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_StateD_f77555d167 = True
    with state._heap.frame(state, (local_t2p_l17259_200c1df7bb_0, local_t2p_l17260_990dc32740_1, local_t2p_l17261_36fdd4ff8e_2, local_t2p_l17262_a2c548ee95_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l17260_990dc32740_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l17262_a2c548ee95_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l17259_200c1df7bb_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l17262_a2c548ee95_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_StateD_ab04eca356(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_StateD_e366b28461(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_e366b28461"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_StateD_203376e3d5 = False
def fn_packages_client_ui_primitives_src_StateD_203376e3d5(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_203376e3d5"
    global _linked_fn_packages_client_ui_primitives_src_StateD_203376e3d5, unit_232313f05355
    if not _linked_fn_packages_client_ui_primitives_src_StateD_203376e3d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_packages_client_ui_primitives_src_StateD_203376e3d5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("packages_client_ui_primitives_src_StateDot_tsx:2008")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("StateDot")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(True)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_ui_primitives_src_StateD_f77555d167(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_f77555d167, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_f77555d167), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_e4fca33464 = False
def fn_packages_client_ui_primitives_src_StateD_e4fca33464(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_StateD_e4fca33464"
    global _linked_fn_packages_client_ui_primitives_src_StateD_e4fca33464, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_StateD_e4fca33464:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_StateD_e4fca33464 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_cf3ebba890(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_cf3ebba890, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_cf3ebba890), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_8273b9acec(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_8273b9acec, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_8273b9acec), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_e43e139733(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_e43e139733, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_e43e139733), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_StateD_1c9c1c37d9), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_StateD_3fdd5685b0 = False
def fn_packages_client_ui_primitives_src_StateD_3fdd5685b0(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_3fdd5685b0"
    global _linked_fn_packages_client_ui_primitives_src_StateD_3fdd5685b0, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_StateD_3fdd5685b0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_StateD_3fdd5685b0 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46321_a99f4e85f7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46321_a99f4e85f7_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_StateD_da9c967355(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_StateD_da9c967355"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_StateD_e4fca33464(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_StateD_fd2286691a(state):
    "Generated function: fn_packages_client_ui_primitives_src_StateD_fd2286691a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_StateD_3fdd5685b0(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_StateD_4ee58bc978(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_StateD_4ee58bc978"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_StateD_da9c967355(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
