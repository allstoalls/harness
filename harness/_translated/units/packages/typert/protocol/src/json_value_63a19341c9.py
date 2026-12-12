# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_packages_typert_protocol_src_js_5977e025f8 = False
def fn_t2p_main_packages_typert_protocol_src_js_5977e025f8(state, local_t2p_l22257_d30b3312ca_0, local_t2p_l22258_f76b2eb65c_1, local_t2p_l22259_7e4d7daee8_2, local_t2p_l22260_d911293427_3):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_5977e025f8"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_5977e025f8, unit_232313f05355, unit_8bbb157562b1, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_5977e025f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_packages_typert_protocol_src_js_5977e025f8 = True
    with state._heap.frame(state, (local_t2p_l22257_d30b3312ca_0, local_t2p_l22258_f76b2eb65c_1, local_t2p_l22259_7e4d7daee8_2, local_t2p_l22260_d911293427_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p_main_packages_typert_protocol_src_json_value_ts:976")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("visitJsonValue")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(2.0)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e), (state, ))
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
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l22260_d911293427_3.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("Set")
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(True)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_21, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l22261_d58f89be09_25 = _roots.bind(_Cell(value_25))
                            finally:
                                _roots.heap.poll()
                            value_27 = _roots.keep(local_t2p_l22261_d58f89be09_25)
                            value_28 = _roots.keep(value_27)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_24, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_20, value_31], 2))
                        local_t2p_l22262_49fc95dbb1_32 = _roots.bind(_Cell(value_32))
                    value_34 = _roots.keep(local_t2p_l22262_49fc95dbb1_32)
                    value_35 = _roots.keep(value_34)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("visitJsonValue")
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_17, value_36, value_37, value_38)
                _roots.operands[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_8650a39095 = False
def fn_t2p_main_packages_typert_protocol_src_js_8650a39095(state, local_t2p_l22263_e557b3a05b_0, local_t2p_l22264_ad964f5622_1, local_t2p_l22265_1cdb8d7ed9_2, local_t2p_l22266_4a6c4343fa_3):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_8650a39095"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_8650a39095, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_8650a39095:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_packages_typert_protocol_src_js_8650a39095 = True
    with state._heap.frame(state, (local_t2p_l22263_e557b3a05b_0, local_t2p_l22264_ad964f5622_1, local_t2p_l22265_1cdb8d7ed9_2, local_t2p_l22266_4a6c4343fa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l22266_4a6c4343fa_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("undefined")
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(True)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_7, value_11)
                        value_13 = value_12
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                        _roots.operands[-1].append(value_14)
                        local_t2p_l22267_a26e31c7f4_14 = _roots.bind(_Cell(value_14))
                    value_16 = local_t2p_l22267_a26e31c7f4_14.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l22267_a26e31c7f4_14.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_20 = value_22
                    else:
                        value_23 = _Cell("t2p_main_packages_typert_protocol_src_json_value_ts:408")
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("isRemoteJsonValue")
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(1.0)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell("")
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(True)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(True)
                        _roots.operands[-1].append(value_28)
                        def value_29():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_main_packages_typert_protocol_src_js_d089b04107(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_29()
                            return _Function(fn_t2p_main_packages_typert_protocol_src_js_d089b04107, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_d089b04107), (state, ))
                        value_30 = _roots.keep(value_29())
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_23, value_24, value_25, value_26, value_27, value_28, value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = local_t2p_l22266_4a6c4343fa_3.get()
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                value_38 = _Cell(value_37)
                                value_39 = _Vector([value_38], 1)
                                local_t2p_l22268_b62ebb971f_39 = _roots.bind(_Cell(value_39))
                            finally:
                                _roots.heap.poll()
                            value_41 = _roots.keep(local_t2p_l22268_b62ebb971f_39)
                            value_42 = _roots.keep(value_41)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell("isRemoteJsonValue")
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(True)
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_33, value_35, value_43, value_44, value_45)
                        _roots.operands[-1].append(value_46)
                        value_20 = value_46
                    value_47 = _roots.keep(value_20)
                _roots.operands[0].append(value_47)
                return value_47
            try:
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_82cfb52976 = False
def fn_t2p_main_packages_typert_protocol_src_js_82cfb52976(state, local_t2p_l22269_3367f1f834_0, local_t2p_l22270_0fedb1b789_1, local_t2p_l22271_ebb7975589_2, local_t2p_l22272_cd744ba7a6_3, local_t2p_l22273_63bd795d82_4):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_82cfb52976"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_82cfb52976, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_82cfb52976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_packages_typert_protocol_src_js_82cfb52976 = True
    with state._heap.frame(state, (local_t2p_l22269_3367f1f834_0, local_t2p_l22270_0fedb1b789_1, local_t2p_l22271_ebb7975589_2, local_t2p_l22272_cd744ba7a6_3, local_t2p_l22273_63bd795d82_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_6 = local_t2p_l22272_cd744ba7a6_3.get()
                                _roots.operands[-1].append(value_6)
                                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                                _roots.operands[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _roots.operands[-1].append(value_8)
                                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _roots.operands[-1].append(value_10)
                                value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_8, value_10)
                                value_12 = value_11
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_12,))
                                _roots.operands[-1].append(value_13)
                                local_t2p_l22274_70c780b3fe_13 = _roots.bind(_Cell(value_13))
                            value_15 = local_t2p_l22274_70c780b3fe_13.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_17)
                            if value_18:
                                value_20 = local_t2p_l22274_70c780b3fe_13.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_19 = value_21
                            else:
                                value_22 = local_t2p_l22272_cd744ba7a6_3.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_24)
                                value_26 = value_25
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = "string"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_29,))
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_28, value_31)
                                value_33 = value_32
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_33,))
                                _roots.operands[-1].append(value_34)
                                value_19 = value_34
                            value_35 = _roots.keep(value_19)
                        local_t2p_l22275_e46ae9aa79_35 = _roots.bind(_Cell(value_35))
                    value_37 = local_t2p_l22275_e46ae9aa79_35.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                    _roots.operands[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                    if value_40:
                        value_42 = local_t2p_l22275_e46ae9aa79_35.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_41 = value_43
                    else:
                        value_44 = local_t2p_l22272_cd744ba7a6_3.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_46)
                        value_48 = value_47
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_48,))
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = "boolean"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_51,))
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_50, value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_55,))
                        _roots.operands[-1].append(value_56)
                        value_41 = value_56
                    value_57 = _roots.keep(value_41)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_58)
                if value_59:
                    with _roots.heap.statement_context:
                        value_60 = True
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_60,))
                        _roots.operands[-1].append(value_61)
                        raise _Return(value_61)
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l22272_cd744ba7a6_3.get()
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_64)
                value_66 = value_65
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_66,))
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = "number"
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_69,))
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_68, value_71)
                value_73 = value_72
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_73,))
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_75)
                if value_76:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_77 = _Cell("Number")
                                        _roots.operands[-1].append(value_77)
                                        value_78 = _Cell(True)
                                        _roots.operands[-1].append(value_78)
                                        value_79 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_77, value_78)
                                        _roots.operands[-1].append(value_79)
                                        local_t2p_l22276_a57fc5360e_79 = _roots.bind(_Cell(value_79))
                                    with _roots.heap.statement_context:
                                        value_81 = local_t2p_l22276_a57fc5360e_79.get()
                                        _roots.operands[-1].append(value_81)
                                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                        _roots.operands[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _roots.operands[-1].append(value_83)
                                        value_84 = "isFinite"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_84,))
                                        _roots.operands[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _roots.operands[-1].append(value_86)
                                        value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_83, value_86)
                                        _roots.operands[-1].append(value_87)
                                        local_t2p_l22277_d41edd321f_87 = _roots.bind(_Cell(value_87))
                                    with _roots.heap.statement_context:
                                        value_89 = local_t2p_l22276_a57fc5360e_79.get()
                                        _roots.operands[-1].append(value_89)
                                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                        _roots.operands[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _roots.operands[-1].append(value_91)
                                        value_92 = local_t2p_l22277_d41edd321f_87.get()
                                        _roots.operands[-1].append(value_92)
                                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                        _roots.operands[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _roots.operands[-1].append(value_94)
                                        value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_91, value_94)
                                        _roots.operands[-1].append(value_95)
                                        local_t2p_l22278_dbf617ffe6_95 = _roots.bind(_Cell(value_95))
                                    value_97 = local_t2p_l22278_dbf617ffe6_95.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = local_t2p_l22276_a57fc5360e_79.get()
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = local_t2p_l22277_d41edd321f_87.get()
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _roots.operands[-1].append(value_105)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_106 = local_t2p_l22272_cd744ba7a6_3.get()
                                            value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                            value_108 = _Cell(value_107)
                                            value_109 = _Vector([value_108], 1)
                                            local_t2p_l22279_9679379cad_109 = _roots.bind(_Cell(value_109))
                                        finally:
                                            _roots.heap.poll()
                                        value_111 = _roots.keep(local_t2p_l22279_9679379cad_109)
                                        value_112 = _roots.keep(value_111)
                                    value_113 = _Cell(value_112)
                                    _roots.operands[-1].append(value_113)
                                    value_114 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_99, value_102, value_105, value_113)
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _roots.keep(value_114)
                                local_t2p_l22280_2bf61e88a8_115 = _roots.bind(_Cell(value_115))
                            value_117 = local_t2p_l22280_2bf61e88a8_115.get()
                            _roots.operands[-1].append(value_117)
                            value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                            _roots.operands[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_119)
                            if value_120:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_122 = _Cell("Object")
                                        _roots.operands[-1].append(value_122)
                                        value_123 = _Cell(True)
                                        _roots.operands[-1].append(value_123)
                                        value_124 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_122, value_123)
                                        _roots.operands[-1].append(value_124)
                                        local_t2p_l22281_db67bfdf12_124 = _roots.bind(_Cell(value_124))
                                    with _roots.heap.statement_context:
                                        value_126 = local_t2p_l22281_db67bfdf12_124.get()
                                        _roots.operands[-1].append(value_126)
                                        value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                        _roots.operands[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _roots.operands[-1].append(value_128)
                                        value_129 = "is"
                                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_129,))
                                        _roots.operands[-1].append(value_130)
                                        value_131 = _Cell(value_130)
                                        _roots.operands[-1].append(value_131)
                                        value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_128, value_131)
                                        _roots.operands[-1].append(value_132)
                                        local_t2p_l22282_7719f266fe_132 = _roots.bind(_Cell(value_132))
                                    with _roots.heap.statement_context:
                                        value_134 = local_t2p_l22281_db67bfdf12_124.get()
                                        _roots.operands[-1].append(value_134)
                                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = local_t2p_l22282_7719f266fe_132.get()
                                        _roots.operands[-1].append(value_137)
                                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                                        _roots.operands[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _roots.operands[-1].append(value_139)
                                        value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_136, value_139)
                                        _roots.operands[-1].append(value_140)
                                        local_t2p_l22283_b8370f62ae_140 = _roots.bind(_Cell(value_140))
                                    value_142 = local_t2p_l22283_b8370f62ae_140.get()
                                    _roots.operands[-1].append(value_142)
                                    value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = local_t2p_l22281_db67bfdf12_124.get()
                                    _roots.operands[-1].append(value_145)
                                    value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                    _roots.operands[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _roots.operands[-1].append(value_147)
                                    value_148 = local_t2p_l22282_7719f266fe_132.get()
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _roots.operands[-1].append(value_150)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_151 = local_t2p_l22272_cd744ba7a6_3.get()
                                            _roots.operands[-1].append(value_151)
                                            value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                                            _roots.operands[-1].append(value_152)
                                            value_153 = _Cell(value_152)
                                            _roots.operands[-1].append(value_153)
                                            value_154 = 0.0
                                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_154,))
                                            _roots.operands[-1].append(value_155)
                                            value_156 = _Cell(value_155)
                                            _roots.operands[-1].append(value_156)
                                            value_157 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_156)
                                            value_158 = _roots.keep(-(value_157))
                                            value_159 = value_158
                                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_159,))
                                            _roots.operands[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _roots.operands[-1].append(value_161)
                                            value_162 = _roots.keep(_Vector([value_153, value_161], 2))
                                            local_t2p_l22284_d798787ba9_162 = _roots.bind(_Cell(value_162))
                                        value_164 = _roots.keep(local_t2p_l22284_d798787ba9_162)
                                        value_165 = _roots.keep(value_164)
                                    value_166 = _Cell(value_165)
                                    _roots.operands[-1].append(value_166)
                                    value_167 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_144, value_147, value_150, value_166)
                                    _roots.operands[-1].append(value_167)
                                    value_168 = _roots.keep(value_167)
                                value_169 = _Cell(value_168)
                                _roots.operands[-1].append(value_169)
                                value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_169)
                                value_171 = _roots.keep(not (value_170))
                                value_172 = value_171
                                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_172,))
                                _roots.operands[-1].append(value_173)
                                value_121 = value_173
                            else:
                                value_174 = local_t2p_l22280_2bf61e88a8_115.get()
                                _roots.operands[-1].append(value_174)
                                value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                                _roots.operands[-1].append(value_175)
                                value_121 = value_175
                            value_176 = _roots.keep(value_121)
                        raise _Return(value_176)
                else:
                    pass
            with _roots.heap.statement_context:
                value_177 = local_t2p_l22272_cd744ba7a6_3.get()
                _roots.operands[-1].append(value_177)
                value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                _roots.operands[-1].append(value_178)
                value_179 = _Cell(value_178)
                _roots.operands[-1].append(value_179)
                value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_179)
                value_181 = value_180
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_181,))
                _roots.operands[-1].append(value_182)
                value_183 = _Cell(value_182)
                _roots.operands[-1].append(value_183)
                value_184 = "object"
                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_184,))
                _roots.operands[-1].append(value_185)
                value_186 = _Cell(value_185)
                _roots.operands[-1].append(value_186)
                value_187 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_183, value_186)
                value_188 = _roots.keep(not (value_187))
                value_189 = value_188
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_189,))
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_191)
                if value_192:
                    with _roots.heap.statement_context:
                        value_193 = False
                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_193,))
                        _roots.operands[-1].append(value_194)
                        raise _Return(value_194)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_195 = local_t2p_l22273_63bd795d82_4.get()
                        value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                        local_t2p_l22285_cf83363620_196 = _roots.bind(_Cell(value_196))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_198 = local_t2p_l22285_cf83363620_196.get()
                        _roots.operands[-1].append(value_198)
                        value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                        _roots.operands[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        value_201 = "has"
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_201,))
                        _roots.operands[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _roots.operands[-1].append(value_203)
                        value_204 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_200, value_203)
                        _roots.operands[-1].append(value_204)
                        local_t2p_l22286_a566a9aa2e_204 = _roots.bind(_Cell(value_204))
                    with _roots.heap.statement_context:
                        value_206 = local_t2p_l22285_cf83363620_196.get()
                        _roots.operands[-1].append(value_206)
                        value_207 = _storage._copy_37f69ecb266d05(value_206, False)
                        _roots.operands[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _roots.operands[-1].append(value_208)
                        value_209 = local_t2p_l22286_a566a9aa2e_204.get()
                        _roots.operands[-1].append(value_209)
                        value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                        _roots.operands[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _roots.operands[-1].append(value_211)
                        value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_208, value_211)
                        _roots.operands[-1].append(value_212)
                        local_t2p_l22287_9d13409fd9_212 = _roots.bind(_Cell(value_212))
                    value_214 = local_t2p_l22287_9d13409fd9_212.get()
                    _roots.operands[-1].append(value_214)
                    value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                    _roots.operands[-1].append(value_215)
                    value_216 = _Cell(value_215)
                    _roots.operands[-1].append(value_216)
                    value_217 = local_t2p_l22285_cf83363620_196.get()
                    _roots.operands[-1].append(value_217)
                    value_218 = _storage._copy_37f69ecb266d05(value_217, False)
                    _roots.operands[-1].append(value_218)
                    value_219 = _Cell(value_218)
                    _roots.operands[-1].append(value_219)
                    value_220 = local_t2p_l22286_a566a9aa2e_204.get()
                    _roots.operands[-1].append(value_220)
                    value_221 = _storage._copy_37f69ecb266d05(value_220, False)
                    _roots.operands[-1].append(value_221)
                    value_222 = _Cell(value_221)
                    _roots.operands[-1].append(value_222)
                    with _roots.heap.scope_context:
                        try:
                            value_223 = local_t2p_l22272_cd744ba7a6_3.get()
                            value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                            value_225 = _Cell(value_224)
                            value_226 = _Vector([value_225], 1)
                            local_t2p_l22288_da9cd2a4a6_226 = _roots.bind(_Cell(value_226))
                        finally:
                            _roots.heap.poll()
                        value_228 = _roots.keep(local_t2p_l22288_da9cd2a4a6_226)
                        value_229 = _roots.keep(value_228)
                    value_230 = _Cell(value_229)
                    _roots.operands[-1].append(value_230)
                    value_231 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_216, value_219, value_222, value_230)
                    _roots.operands[-1].append(value_231)
                    value_232 = _roots.keep(value_231)
                value_233 = _Cell(value_232)
                _roots.operands[-1].append(value_233)
                value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_233)
                if value_234:
                    with _roots.heap.statement_context:
                        value_235 = False
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_235,))
                        _roots.operands[-1].append(value_236)
                        raise _Return(value_236)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_237 = local_t2p_l22273_63bd795d82_4.get()
                        value_238 = _storage._copy_37f69ecb266d05(value_237, False)
                        local_t2p_l22289_b81278a5de_238 = _roots.bind(_Cell(value_238))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_240 = local_t2p_l22289_b81278a5de_238.get()
                        _roots.operands[-1].append(value_240)
                        value_241 = _storage._copy_37f69ecb266d05(value_240, False)
                        _roots.operands[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _roots.operands[-1].append(value_242)
                        value_243 = "add"
                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_243,))
                        _roots.operands[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        value_246 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_242, value_245)
                        _roots.operands[-1].append(value_246)
                        local_t2p_l22290_42e074528b_246 = _roots.bind(_Cell(value_246))
                    with _roots.heap.statement_context:
                        value_248 = local_t2p_l22289_b81278a5de_238.get()
                        _roots.operands[-1].append(value_248)
                        value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                        _roots.operands[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        value_251 = local_t2p_l22290_42e074528b_246.get()
                        _roots.operands[-1].append(value_251)
                        value_252 = _storage._copy_37f69ecb266d05(value_251, False)
                        _roots.operands[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _roots.operands[-1].append(value_253)
                        value_254 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_250, value_253)
                        _roots.operands[-1].append(value_254)
                        local_t2p_l22291_26e9f66d57_254 = _roots.bind(_Cell(value_254))
                    value_256 = local_t2p_l22291_26e9f66d57_254.get()
                    _roots.operands[-1].append(value_256)
                    value_257 = _storage._copy_37f69ecb266d05(value_256, False)
                    _roots.operands[-1].append(value_257)
                    value_258 = _Cell(value_257)
                    _roots.operands[-1].append(value_258)
                    value_259 = local_t2p_l22289_b81278a5de_238.get()
                    _roots.operands[-1].append(value_259)
                    value_260 = _storage._copy_37f69ecb266d05(value_259, False)
                    _roots.operands[-1].append(value_260)
                    value_261 = _Cell(value_260)
                    _roots.operands[-1].append(value_261)
                    value_262 = local_t2p_l22290_42e074528b_246.get()
                    _roots.operands[-1].append(value_262)
                    value_263 = _storage._copy_37f69ecb266d05(value_262, False)
                    _roots.operands[-1].append(value_263)
                    value_264 = _Cell(value_263)
                    _roots.operands[-1].append(value_264)
                    with _roots.heap.scope_context:
                        try:
                            value_265 = local_t2p_l22272_cd744ba7a6_3.get()
                            value_266 = _storage._copy_37f69ecb266d05(value_265, False)
                            value_267 = _Cell(value_266)
                            value_268 = _Vector([value_267], 1)
                            local_t2p_l22292_47d6483e44_268 = _roots.bind(_Cell(value_268))
                        finally:
                            _roots.heap.poll()
                        value_270 = _roots.keep(local_t2p_l22292_47d6483e44_268)
                        value_271 = _roots.keep(value_270)
                    value_272 = _Cell(value_271)
                    _roots.operands[-1].append(value_272)
                    value_273 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_258, value_261, value_264, value_272)
                    _roots.operands[-1].append(value_273)
                    value_274 = _roots.keep(value_273)
            with _roots.heap.statement_context:
                value_275 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_277 = _Cell("prototype")
                                _roots.operands[-1].append(value_277)
                                value_278 = _Cell(False)
                                _roots.operands[-1].append(value_278)
                                value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_277, value_278)
                                _roots.operands[-1].append(value_279)
                                local_t2p_l22293_c65bcbca02_279 = _roots.bind(_Cell(value_279))
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_281 = _Cell("Array")
                                        _roots.operands[-1].append(value_281)
                                        value_282 = _Cell(True)
                                        _roots.operands[-1].append(value_282)
                                        value_283 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_281, value_282)
                                        _roots.operands[-1].append(value_283)
                                        local_t2p_l22294_3761f296f9_283 = _roots.bind(_Cell(value_283))
                                    with _roots.heap.statement_context:
                                        value_285 = local_t2p_l22294_3761f296f9_283.get()
                                        _roots.operands[-1].append(value_285)
                                        value_286 = _storage._copy_37f69ecb266d05(value_285, False)
                                        _roots.operands[-1].append(value_286)
                                        value_287 = _Cell(value_286)
                                        _roots.operands[-1].append(value_287)
                                        value_288 = "isArray"
                                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_288,))
                                        _roots.operands[-1].append(value_289)
                                        value_290 = _Cell(value_289)
                                        _roots.operands[-1].append(value_290)
                                        value_291 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_287, value_290)
                                        _roots.operands[-1].append(value_291)
                                        local_t2p_l22295_9c374e5608_291 = _roots.bind(_Cell(value_291))
                                    with _roots.heap.statement_context:
                                        value_293 = local_t2p_l22294_3761f296f9_283.get()
                                        _roots.operands[-1].append(value_293)
                                        value_294 = _storage._copy_37f69ecb266d05(value_293, False)
                                        _roots.operands[-1].append(value_294)
                                        value_295 = _Cell(value_294)
                                        _roots.operands[-1].append(value_295)
                                        value_296 = local_t2p_l22295_9c374e5608_291.get()
                                        _roots.operands[-1].append(value_296)
                                        value_297 = _storage._copy_37f69ecb266d05(value_296, False)
                                        _roots.operands[-1].append(value_297)
                                        value_298 = _Cell(value_297)
                                        _roots.operands[-1].append(value_298)
                                        value_299 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_295, value_298)
                                        _roots.operands[-1].append(value_299)
                                        local_t2p_l22296_e0cbfa13f7_299 = _roots.bind(_Cell(value_299))
                                    value_301 = local_t2p_l22296_e0cbfa13f7_299.get()
                                    _roots.operands[-1].append(value_301)
                                    value_302 = _storage._copy_37f69ecb266d05(value_301, False)
                                    _roots.operands[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _roots.operands[-1].append(value_303)
                                    value_304 = local_t2p_l22294_3761f296f9_283.get()
                                    _roots.operands[-1].append(value_304)
                                    value_305 = _storage._copy_37f69ecb266d05(value_304, False)
                                    _roots.operands[-1].append(value_305)
                                    value_306 = _Cell(value_305)
                                    _roots.operands[-1].append(value_306)
                                    value_307 = local_t2p_l22295_9c374e5608_291.get()
                                    _roots.operands[-1].append(value_307)
                                    value_308 = _storage._copy_37f69ecb266d05(value_307, False)
                                    _roots.operands[-1].append(value_308)
                                    value_309 = _Cell(value_308)
                                    _roots.operands[-1].append(value_309)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_310 = local_t2p_l22272_cd744ba7a6_3.get()
                                            value_311 = _storage._copy_37f69ecb266d05(value_310, False)
                                            value_312 = _Cell(value_311)
                                            value_313 = _Vector([value_312], 1)
                                            local_t2p_l22297_578ea05d52_313 = _roots.bind(_Cell(value_313))
                                        finally:
                                            _roots.heap.poll()
                                        value_315 = _roots.keep(local_t2p_l22297_578ea05d52_313)
                                        value_316 = _roots.keep(value_315)
                                    value_317 = _Cell(value_316)
                                    _roots.operands[-1].append(value_317)
                                    value_318 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_303, value_306, value_309, value_317)
                                    _roots.operands[-1].append(value_318)
                                    value_319 = _roots.keep(value_318)
                                value_320 = _Cell(value_319)
                                _roots.operands[-1].append(value_320)
                                value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_320)
                                if value_321:
                                    with _roots.heap.statement_context:
                                        def value_322():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_323 = _Cell("Object")
                                                            _roots.operands[-1].append(value_323)
                                                            value_324 = _Cell(True)
                                                            _roots.operands[-1].append(value_324)
                                                            value_325 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_323, value_324)
                                                            _roots.operands[-1].append(value_325)
                                                            local_t2p_l22298_b72b199565_325 = _roots.bind(_Cell(value_325))
                                                        with _roots.heap.statement_context:
                                                            value_327 = local_t2p_l22298_b72b199565_325.get()
                                                            _roots.operands[-1].append(value_327)
                                                            value_328 = _storage._copy_37f69ecb266d05(value_327, False)
                                                            _roots.operands[-1].append(value_328)
                                                            value_329 = _Cell(value_328)
                                                            _roots.operands[-1].append(value_329)
                                                            value_330 = "getPrototypeOf"
                                                            value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_330,))
                                                            _roots.operands[-1].append(value_331)
                                                            value_332 = _Cell(value_331)
                                                            _roots.operands[-1].append(value_332)
                                                            value_333 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_329, value_332)
                                                            _roots.operands[-1].append(value_333)
                                                            local_t2p_l22299_f8101a8f97_333 = _roots.bind(_Cell(value_333))
                                                        with _roots.heap.statement_context:
                                                            value_335 = local_t2p_l22298_b72b199565_325.get()
                                                            _roots.operands[-1].append(value_335)
                                                            value_336 = _storage._copy_37f69ecb266d05(value_335, False)
                                                            _roots.operands[-1].append(value_336)
                                                            value_337 = _Cell(value_336)
                                                            _roots.operands[-1].append(value_337)
                                                            value_338 = local_t2p_l22299_f8101a8f97_333.get()
                                                            _roots.operands[-1].append(value_338)
                                                            value_339 = _storage._copy_37f69ecb266d05(value_338, False)
                                                            _roots.operands[-1].append(value_339)
                                                            value_340 = _Cell(value_339)
                                                            _roots.operands[-1].append(value_340)
                                                            value_341 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_337, value_340)
                                                            _roots.operands[-1].append(value_341)
                                                            local_t2p_l22300_826981ca8b_341 = _roots.bind(_Cell(value_341))
                                                        value_343 = local_t2p_l22300_826981ca8b_341.get()
                                                        _roots.operands[-1].append(value_343)
                                                        value_344 = _storage._copy_37f69ecb266d05(value_343, False)
                                                        _roots.operands[-1].append(value_344)
                                                        value_345 = _Cell(value_344)
                                                        _roots.operands[-1].append(value_345)
                                                        value_346 = local_t2p_l22298_b72b199565_325.get()
                                                        _roots.operands[-1].append(value_346)
                                                        value_347 = _storage._copy_37f69ecb266d05(value_346, False)
                                                        _roots.operands[-1].append(value_347)
                                                        value_348 = _Cell(value_347)
                                                        _roots.operands[-1].append(value_348)
                                                        value_349 = local_t2p_l22299_f8101a8f97_333.get()
                                                        _roots.operands[-1].append(value_349)
                                                        value_350 = _storage._copy_37f69ecb266d05(value_349, False)
                                                        _roots.operands[-1].append(value_350)
                                                        value_351 = _Cell(value_350)
                                                        _roots.operands[-1].append(value_351)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_352 = local_t2p_l22272_cd744ba7a6_3.get()
                                                                value_353 = _storage._copy_37f69ecb266d05(value_352, False)
                                                                value_354 = _Cell(value_353)
                                                                value_355 = _Vector([value_354], 1)
                                                                local_t2p_l22301_f22e430325_355 = _roots.bind(_Cell(value_355))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_357 = _roots.keep(local_t2p_l22301_f22e430325_355)
                                                            value_358 = _roots.keep(value_357)
                                                        value_359 = _Cell(value_358)
                                                        _roots.operands[-1].append(value_359)
                                                        value_360 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_345, value_348, value_351, value_359)
                                                        _roots.operands[-1].append(value_360)
                                                        value_361 = _roots.keep(value_360)
                                                    value_362 = _Cell(value_361)
                                                    _roots.operands[-1].append(value_362)
                                                    value_363 = _Cell("Array")
                                                    _roots.operands[-1].append(value_363)
                                                    value_364 = _Cell(True)
                                                    _roots.operands[-1].append(value_364)
                                                    value_365 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_363, value_364)
                                                    _roots.operands[-1].append(value_365)
                                                    value_366 = _Cell(value_365)
                                                    _roots.operands[-1].append(value_366)
                                                    value_367 = _Cell("prototype")
                                                    _roots.operands[-1].append(value_367)
                                                    value_368 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_366, value_367)
                                                    _roots.operands[-1].append(value_368)
                                                    value_369 = _Cell(value_368)
                                                    _roots.operands[-1].append(value_369)
                                                    value_370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_362, value_369)
                                                    value_371 = _roots.keep(not (value_370))
                                                    value_372 = value_371
                                                    value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_372,))
                                                    _roots.operands[-1].append(value_373)
                                                    local_t2p_l22302_1cd4063db3_373 = _roots.bind(_Cell(value_373))
                                                value_375 = local_t2p_l22302_1cd4063db3_373.get()
                                                _roots.operands[-1].append(value_375)
                                                value_376 = _storage._copy_37f69ecb266d05(value_375, False)
                                                _roots.operands[-1].append(value_376)
                                                value_377 = _Cell(value_376)
                                                _roots.operands[-1].append(value_377)
                                                value_378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_377)
                                                if value_378:
                                                    value_380 = local_t2p_l22302_1cd4063db3_373.get()
                                                    _roots.operands[-1].append(value_380)
                                                    value_381 = _storage._copy_37f69ecb266d05(value_380, False)
                                                    _roots.operands[-1].append(value_381)
                                                    value_379 = value_381
                                                else:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_382 = _Cell("Reflect")
                                                            _roots.operands[-1].append(value_382)
                                                            value_383 = _Cell(True)
                                                            _roots.operands[-1].append(value_383)
                                                            value_384 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_382, value_383)
                                                            _roots.operands[-1].append(value_384)
                                                            local_t2p_l22303_895b890707_384 = _roots.bind(_Cell(value_384))
                                                        with _roots.heap.statement_context:
                                                            value_386 = local_t2p_l22303_895b890707_384.get()
                                                            _roots.operands[-1].append(value_386)
                                                            value_387 = _storage._copy_37f69ecb266d05(value_386, False)
                                                            _roots.operands[-1].append(value_387)
                                                            value_388 = _Cell(value_387)
                                                            _roots.operands[-1].append(value_388)
                                                            value_389 = "ownKeys"
                                                            value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_389,))
                                                            _roots.operands[-1].append(value_390)
                                                            value_391 = _Cell(value_390)
                                                            _roots.operands[-1].append(value_391)
                                                            value_392 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_388, value_391)
                                                            _roots.operands[-1].append(value_392)
                                                            local_t2p_l22304_d2c77f4113_392 = _roots.bind(_Cell(value_392))
                                                        with _roots.heap.statement_context:
                                                            value_394 = local_t2p_l22303_895b890707_384.get()
                                                            _roots.operands[-1].append(value_394)
                                                            value_395 = _storage._copy_37f69ecb266d05(value_394, False)
                                                            _roots.operands[-1].append(value_395)
                                                            value_396 = _Cell(value_395)
                                                            _roots.operands[-1].append(value_396)
                                                            value_397 = local_t2p_l22304_d2c77f4113_392.get()
                                                            _roots.operands[-1].append(value_397)
                                                            value_398 = _storage._copy_37f69ecb266d05(value_397, False)
                                                            _roots.operands[-1].append(value_398)
                                                            value_399 = _Cell(value_398)
                                                            _roots.operands[-1].append(value_399)
                                                            value_400 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_396, value_399)
                                                            _roots.operands[-1].append(value_400)
                                                            local_t2p_l22305_36f730bb00_400 = _roots.bind(_Cell(value_400))
                                                        value_402 = local_t2p_l22305_36f730bb00_400.get()
                                                        _roots.operands[-1].append(value_402)
                                                        value_403 = _storage._copy_37f69ecb266d05(value_402, False)
                                                        _roots.operands[-1].append(value_403)
                                                        value_404 = _Cell(value_403)
                                                        _roots.operands[-1].append(value_404)
                                                        value_405 = local_t2p_l22303_895b890707_384.get()
                                                        _roots.operands[-1].append(value_405)
                                                        value_406 = _storage._copy_37f69ecb266d05(value_405, False)
                                                        _roots.operands[-1].append(value_406)
                                                        value_407 = _Cell(value_406)
                                                        _roots.operands[-1].append(value_407)
                                                        value_408 = local_t2p_l22304_d2c77f4113_392.get()
                                                        _roots.operands[-1].append(value_408)
                                                        value_409 = _storage._copy_37f69ecb266d05(value_408, False)
                                                        _roots.operands[-1].append(value_409)
                                                        value_410 = _Cell(value_409)
                                                        _roots.operands[-1].append(value_410)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_411 = local_t2p_l22272_cd744ba7a6_3.get()
                                                                value_412 = _storage._copy_37f69ecb266d05(value_411, False)
                                                                value_413 = _Cell(value_412)
                                                                value_414 = _Vector([value_413], 1)
                                                                local_t2p_l22306_2fc69e1808_414 = _roots.bind(_Cell(value_414))
                                                            finally:
                                                                _roots.heap.poll()
                                                            value_416 = _roots.keep(local_t2p_l22306_2fc69e1808_414)
                                                            value_417 = _roots.keep(value_416)
                                                        value_418 = _Cell(value_417)
                                                        _roots.operands[-1].append(value_418)
                                                        value_419 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_404, value_407, value_410, value_418)
                                                        _roots.operands[-1].append(value_419)
                                                        value_420 = _roots.keep(value_419)
                                                    value_421 = _Cell(value_420)
                                                    _roots.operands[-1].append(value_421)
                                                    value_422 = _Cell("length")
                                                    _roots.operands[-1].append(value_422)
                                                    value_423 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_421, value_422)
                                                    _roots.operands[-1].append(value_423)
                                                    value_424 = _Cell(value_423)
                                                    _roots.operands[-1].append(value_424)
                                                    value_425 = local_t2p_l22272_cd744ba7a6_3.get()
                                                    _roots.operands[-1].append(value_425)
                                                    value_426 = _storage._copy_37f69ecb266d05(value_425, False)
                                                    _roots.operands[-1].append(value_426)
                                                    value_427 = _Cell(value_426)
                                                    _roots.operands[-1].append(value_427)
                                                    value_428 = _Cell("length")
                                                    _roots.operands[-1].append(value_428)
                                                    value_429 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_427, value_428)
                                                    _roots.operands[-1].append(value_429)
                                                    value_430 = _Cell(value_429)
                                                    _roots.operands[-1].append(value_430)
                                                    value_431 = 1.0
                                                    value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_431,))
                                                    _roots.operands[-1].append(value_432)
                                                    value_433 = _Cell(value_432)
                                                    _roots.operands[-1].append(value_433)
                                                    value_434 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_430, value_433)
                                                    _roots.operands[-1].append(value_434)
                                                    value_435 = _Cell(value_434)
                                                    _roots.operands[-1].append(value_435)
                                                    value_436 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_424, value_435)
                                                    value_437 = _roots.keep(not (value_436))
                                                    value_438 = value_437
                                                    value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_438,))
                                                    _roots.operands[-1].append(value_439)
                                                    value_379 = value_439
                                                value_440 = _roots.keep(value_379)
                                            return value_440
                                        value_441 = _roots.keep(value_322())
                                        value_442 = _Cell(value_441)
                                        _roots.operands[-1].append(value_442)
                                        value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_442)
                                        if value_443:
                                            def value_444():
                                                with _roots.heap.statement_context:
                                                    value_445 = False
                                                    value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_445,))
                                                    _roots.operands[-1].append(value_446)
                                                    raise _Return(value_446)
                                            value_444()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_447():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_448 = _Cell("index")
                                                    _roots.operands[-1].append(value_448)
                                                    value_449 = _Cell(True)
                                                    _roots.operands[-1].append(value_449)
                                                    value_450 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_448, value_449)
                                                    _roots.operands[-1].append(value_450)
                                                    local_t2p_l22307_06afb30a29_450 = _roots.bind(_Cell(value_450))
                                                with _roots.heap.statement_context:
                                                    value_452 = local_t2p_l22307_06afb30a29_450.get()
                                                    _roots.operands[-1].append(value_452)
                                                    value_453 = _Cell(value_452)
                                                    _roots.operands[-1].append(value_453)
                                                    value_454 = 0.0
                                                    value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_454,))
                                                    _roots.operands[-1].append(value_455)
                                                    value_456 = _Cell(value_455)
                                                    _roots.operands[-1].append(value_456)
                                                    value_457 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_453, value_456)
                                                with _roots.heap.statement_context:
                                                    value_458 = local_t2p_l22307_06afb30a29_450.get()
                                                    _roots.operands[-1].append(value_458)
                                                    value_459 = _Cell(value_458)
                                                    _roots.operands[-1].append(value_459)
                                                    value_460 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_490d89d206(state, value_459)
                                                    _roots.operands[-1].append(value_460)
                                                    local_t2p_l22307_06afb30a29_450.value = value_460
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        with _roots.heap.statement_context:
                                                            value_461 = local_t2p_l22307_06afb30a29_450.get()
                                                            _roots.operands[-1].append(value_461)
                                                            value_462 = _Cell(value_461)
                                                            _roots.operands[-1].append(value_462)
                                                            value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_462)
                                                            _roots.operands[-1].append(value_463)
                                                            value_464 = _Cell(value_463)
                                                            _roots.operands[-1].append(value_464)
                                                            value_465 = local_t2p_l22272_cd744ba7a6_3.get()
                                                            _roots.operands[-1].append(value_465)
                                                            value_466 = _storage._copy_37f69ecb266d05(value_465, False)
                                                            _roots.operands[-1].append(value_466)
                                                            value_467 = _Cell(value_466)
                                                            _roots.operands[-1].append(value_467)
                                                            value_468 = _Cell("length")
                                                            _roots.operands[-1].append(value_468)
                                                            value_469 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_467, value_468)
                                                            _roots.operands[-1].append(value_469)
                                                            value_470 = _Cell(value_469)
                                                            _roots.operands[-1].append(value_470)
                                                            value_471 = _Cell("Lt")
                                                            _roots.operands[-1].append(value_471)
                                                            value_472 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_464, value_470, value_471)
                                                            value_473 = value_472
                                                            value_474 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_473,))
                                                            _roots.operands[-1].append(value_474)
                                                            value_475 = _Cell(value_474)
                                                            _roots.operands[-1].append(value_475)
                                                            value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_475)
                                                            value_477 = value_476
                                                        if not value_477:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_478 = _Cell("Object")
                                                                                _roots.operands[-1].append(value_478)
                                                                                value_479 = _Cell(True)
                                                                                _roots.operands[-1].append(value_479)
                                                                                value_480 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_478, value_479)
                                                                                _roots.operands[-1].append(value_480)
                                                                                local_t2p_l22308_65cf54296e_480 = _roots.bind(_Cell(value_480))
                                                                            with _roots.heap.statement_context:
                                                                                value_482 = local_t2p_l22308_65cf54296e_480.get()
                                                                                _roots.operands[-1].append(value_482)
                                                                                value_483 = _storage._copy_37f69ecb266d05(value_482, False)
                                                                                _roots.operands[-1].append(value_483)
                                                                                value_484 = _Cell(value_483)
                                                                                _roots.operands[-1].append(value_484)
                                                                                value_485 = "hasOwn"
                                                                                value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_485,))
                                                                                _roots.operands[-1].append(value_486)
                                                                                value_487 = _Cell(value_486)
                                                                                _roots.operands[-1].append(value_487)
                                                                                value_488 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_484, value_487)
                                                                                _roots.operands[-1].append(value_488)
                                                                                local_t2p_l22309_d82b148bab_488 = _roots.bind(_Cell(value_488))
                                                                            with _roots.heap.statement_context:
                                                                                value_490 = local_t2p_l22308_65cf54296e_480.get()
                                                                                _roots.operands[-1].append(value_490)
                                                                                value_491 = _storage._copy_37f69ecb266d05(value_490, False)
                                                                                _roots.operands[-1].append(value_491)
                                                                                value_492 = _Cell(value_491)
                                                                                _roots.operands[-1].append(value_492)
                                                                                value_493 = local_t2p_l22309_d82b148bab_488.get()
                                                                                _roots.operands[-1].append(value_493)
                                                                                value_494 = _storage._copy_37f69ecb266d05(value_493, False)
                                                                                _roots.operands[-1].append(value_494)
                                                                                value_495 = _Cell(value_494)
                                                                                _roots.operands[-1].append(value_495)
                                                                                value_496 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_492, value_495)
                                                                                _roots.operands[-1].append(value_496)
                                                                                local_t2p_l22310_d6bd07bdf4_496 = _roots.bind(_Cell(value_496))
                                                                            value_498 = local_t2p_l22310_d6bd07bdf4_496.get()
                                                                            _roots.operands[-1].append(value_498)
                                                                            value_499 = _storage._copy_37f69ecb266d05(value_498, False)
                                                                            _roots.operands[-1].append(value_499)
                                                                            value_500 = _Cell(value_499)
                                                                            _roots.operands[-1].append(value_500)
                                                                            value_501 = local_t2p_l22308_65cf54296e_480.get()
                                                                            _roots.operands[-1].append(value_501)
                                                                            value_502 = _storage._copy_37f69ecb266d05(value_501, False)
                                                                            _roots.operands[-1].append(value_502)
                                                                            value_503 = _Cell(value_502)
                                                                            _roots.operands[-1].append(value_503)
                                                                            value_504 = local_t2p_l22309_d82b148bab_488.get()
                                                                            _roots.operands[-1].append(value_504)
                                                                            value_505 = _storage._copy_37f69ecb266d05(value_504, False)
                                                                            _roots.operands[-1].append(value_505)
                                                                            value_506 = _Cell(value_505)
                                                                            _roots.operands[-1].append(value_506)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_507 = local_t2p_l22272_cd744ba7a6_3.get()
                                                                                    _roots.operands[-1].append(value_507)
                                                                                    value_508 = _storage._copy_37f69ecb266d05(value_507, False)
                                                                                    _roots.operands[-1].append(value_508)
                                                                                    value_509 = _Cell(value_508)
                                                                                    _roots.operands[-1].append(value_509)
                                                                                    value_510 = local_t2p_l22307_06afb30a29_450.get()
                                                                                    _roots.operands[-1].append(value_510)
                                                                                    value_511 = _Cell(value_510)
                                                                                    _roots.operands[-1].append(value_511)
                                                                                    value_512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_511)
                                                                                    _roots.operands[-1].append(value_512)
                                                                                    value_513 = _Cell(value_512)
                                                                                    _roots.operands[-1].append(value_513)
                                                                                    value_514 = _roots.keep(_Vector([value_509, value_513], 2))
                                                                                    local_t2p_l22311_300dab39fa_514 = _roots.bind(_Cell(value_514))
                                                                                value_516 = _roots.keep(local_t2p_l22311_300dab39fa_514)
                                                                                value_517 = _roots.keep(value_516)
                                                                            value_518 = _Cell(value_517)
                                                                            _roots.operands[-1].append(value_518)
                                                                            value_519 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_500, value_503, value_506, value_518)
                                                                            _roots.operands[-1].append(value_519)
                                                                            value_520 = _roots.keep(value_519)
                                                                        value_521 = _Cell(value_520)
                                                                        _roots.operands[-1].append(value_521)
                                                                        value_522 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_521)
                                                                        value_523 = _roots.keep(not (value_522))
                                                                        value_524 = value_523
                                                                        value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_524,))
                                                                        _roots.operands[-1].append(value_525)
                                                                        local_t2p_l22312_7803b03a12_525 = _roots.bind(_Cell(value_525))
                                                                    value_527 = local_t2p_l22312_7803b03a12_525.get()
                                                                    _roots.operands[-1].append(value_527)
                                                                    value_528 = _storage._copy_37f69ecb266d05(value_527, False)
                                                                    _roots.operands[-1].append(value_528)
                                                                    value_529 = _Cell(value_528)
                                                                    _roots.operands[-1].append(value_529)
                                                                    value_530 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_529)
                                                                    if value_530:
                                                                        value_532 = local_t2p_l22312_7803b03a12_525.get()
                                                                        _roots.operands[-1].append(value_532)
                                                                        value_533 = _storage._copy_37f69ecb266d05(value_532, False)
                                                                        _roots.operands[-1].append(value_533)
                                                                        value_531 = value_533
                                                                    else:
                                                                        value_534 = _Cell("t2p_main_packages_typert_protocol_src_json_value_ts:976")
                                                                        _roots.operands[-1].append(value_534)
                                                                        value_535 = _Cell("visitJsonValue")
                                                                        _roots.operands[-1].append(value_535)
                                                                        value_536 = _Cell(2.0)
                                                                        _roots.operands[-1].append(value_536)
                                                                        value_537 = _Cell("")
                                                                        _roots.operands[-1].append(value_537)
                                                                        value_538 = _Cell(True)
                                                                        _roots.operands[-1].append(value_538)
                                                                        value_539 = _Cell(True)
                                                                        _roots.operands[-1].append(value_539)
                                                                        def value_540():
                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                return fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                            def clone():
                                                                                return value_540()
                                                                            return _Function(fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e), (state, ))
                                                                        value_541 = _roots.keep(value_540())
                                                                        value_542 = _Cell(value_541)
                                                                        _roots.operands[-1].append(value_542)
                                                                        value_543 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_534, value_535, value_536, value_537, value_538, value_539, value_542)
                                                                        _roots.operands[-1].append(value_543)
                                                                        value_544 = _Cell(value_543)
                                                                        _roots.operands[-1].append(value_544)
                                                                        value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                                        _roots.operands[-1].append(value_545)
                                                                        value_546 = _Cell(value_545)
                                                                        _roots.operands[-1].append(value_546)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_547 = local_t2p_l22272_cd744ba7a6_3.get()
                                                                                _roots.operands[-1].append(value_547)
                                                                                value_548 = _storage._copy_37f69ecb266d05(value_547, False)
                                                                                _roots.operands[-1].append(value_548)
                                                                                value_549 = _Cell(value_548)
                                                                                _roots.operands[-1].append(value_549)
                                                                                value_550 = local_t2p_l22307_06afb30a29_450.get()
                                                                                _roots.operands[-1].append(value_550)
                                                                                value_551 = _Cell(value_550)
                                                                                _roots.operands[-1].append(value_551)
                                                                                value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_551)
                                                                                _roots.operands[-1].append(value_552)
                                                                                value_553 = _Cell(value_552)
                                                                                _roots.operands[-1].append(value_553)
                                                                                value_554 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_549, value_553)
                                                                                _roots.operands[-1].append(value_554)
                                                                                value_555 = _Cell(value_554)
                                                                                _roots.operands[-1].append(value_555)
                                                                                value_556 = local_t2p_l22273_63bd795d82_4.get()
                                                                                _roots.operands[-1].append(value_556)
                                                                                value_557 = _storage._copy_37f69ecb266d05(value_556, False)
                                                                                _roots.operands[-1].append(value_557)
                                                                                value_558 = _Cell(value_557)
                                                                                _roots.operands[-1].append(value_558)
                                                                                value_559 = _roots.keep(_Vector([value_555, value_558], 2))
                                                                                local_t2p_l22313_70b9f3f4d6_559 = _roots.bind(_Cell(value_559))
                                                                            value_561 = _roots.keep(local_t2p_l22313_70b9f3f4d6_559)
                                                                            value_562 = _roots.keep(value_561)
                                                                        value_563 = _Cell(value_562)
                                                                        _roots.operands[-1].append(value_563)
                                                                        value_564 = _Cell("visitJsonValue")
                                                                        _roots.operands[-1].append(value_564)
                                                                        value_565 = _Cell(True)
                                                                        _roots.operands[-1].append(value_565)
                                                                        value_566 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_544, value_546, value_563, value_564, value_565)
                                                                        _roots.operands[-1].append(value_566)
                                                                        value_567 = _Cell(value_566)
                                                                        _roots.operands[-1].append(value_567)
                                                                        value_568 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_567)
                                                                        value_569 = _roots.keep(not (value_568))
                                                                        value_570 = value_569
                                                                        value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_570,))
                                                                        _roots.operands[-1].append(value_571)
                                                                        value_531 = value_571
                                                                    value_572 = _roots.keep(value_531)
                                                                value_573 = _Cell(value_572)
                                                                _roots.operands[-1].append(value_573)
                                                                value_574 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_573)
                                                                if value_574:
                                                                    with _roots.heap.statement_context:
                                                                        value_575 = False
                                                                        value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_575,))
                                                                        _roots.operands[-1].append(value_576)
                                                                        raise _Return(value_576)
                                                                else:
                                                                    pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_577 = local_t2p_l22307_06afb30a29_450.get()
                                                                _roots.operands[-1].append(value_577)
                                                                value_578 = _Cell(value_577)
                                                                _roots.operands[-1].append(value_578)
                                                                value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_490d89d206(state, value_578)
                                                                _roots.operands[-1].append(value_579)
                                                                local_t2p_l22307_06afb30a29_450.value = value_579
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_580 = local_t2p_l22307_06afb30a29_450.get()
                                                                        _roots.operands[-1].append(value_580)
                                                                        value_581 = _Cell(value_580)
                                                                        _roots.operands[-1].append(value_581)
                                                                        value_582 = _Cell("index")
                                                                        _roots.operands[-1].append(value_582)
                                                                        value_583 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_581, value_582)
                                                                        _roots.operands[-1].append(value_583)
                                                                        value_584 = _Cell(value_583)
                                                                        _roots.operands[-1].append(value_584)
                                                                        value_585 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_584)
                                                                        local_t2p_l22314_e1b533f1ff_585 = value_585
                                                                    try:
                                                                        value_587 = local_t2p_l22314_e1b533f1ff_585
                                                                        value_588 = value_587 + 1.0
                                                                        value_589 = value_588
                                                                        value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_589,))
                                                                        local_t2p_l22315_2e0e17b3d3_590 = _roots.bind(_Cell(value_590))
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                    with _roots.heap.statement_context:
                                                                        value_592 = local_t2p_l22307_06afb30a29_450.get()
                                                                        _roots.operands[-1].append(value_592)
                                                                        value_593 = _Cell(value_592)
                                                                        _roots.operands[-1].append(value_593)
                                                                        value_594 = local_t2p_l22315_2e0e17b3d3_590.get()
                                                                        _roots.operands[-1].append(value_594)
                                                                        value_595 = _storage._copy_37f69ecb266d05(value_594, False)
                                                                        _roots.operands[-1].append(value_595)
                                                                        value_596 = _Cell(value_595)
                                                                        _roots.operands[-1].append(value_596)
                                                                        value_597 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_593, value_596)
                                                                    value_598 = local_t2p_l22314_e1b533f1ff_585
                                                                    value_599 = value_598
                                                                    value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_599,))
                                                                    _roots.operands[-1].append(value_600)
                                                                    value_601 = _roots.keep(value_600)
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_447()
                                    with _roots.heap.statement_context:
                                        value_602 = True
                                        value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_602,))
                                        _roots.operands[-1].append(value_603)
                                        raise _Return(value_603)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_604 = local_t2p_l22293_c65bcbca02_279.get()
                                _roots.operands[-1].append(value_604)
                                value_605 = _Cell(value_604)
                                _roots.operands[-1].append(value_605)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_606 = _Cell("Object")
                                        _roots.operands[-1].append(value_606)
                                        value_607 = _Cell(True)
                                        _roots.operands[-1].append(value_607)
                                        value_608 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_606, value_607)
                                        _roots.operands[-1].append(value_608)
                                        local_t2p_l22316_632c41ec0d_608 = _roots.bind(_Cell(value_608))
                                    with _roots.heap.statement_context:
                                        value_610 = local_t2p_l22316_632c41ec0d_608.get()
                                        _roots.operands[-1].append(value_610)
                                        value_611 = _storage._copy_37f69ecb266d05(value_610, False)
                                        _roots.operands[-1].append(value_611)
                                        value_612 = _Cell(value_611)
                                        _roots.operands[-1].append(value_612)
                                        value_613 = "getPrototypeOf"
                                        value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_613,))
                                        _roots.operands[-1].append(value_614)
                                        value_615 = _Cell(value_614)
                                        _roots.operands[-1].append(value_615)
                                        value_616 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_612, value_615)
                                        _roots.operands[-1].append(value_616)
                                        local_t2p_l22317_804578d167_616 = _roots.bind(_Cell(value_616))
                                    with _roots.heap.statement_context:
                                        value_618 = local_t2p_l22316_632c41ec0d_608.get()
                                        _roots.operands[-1].append(value_618)
                                        value_619 = _storage._copy_37f69ecb266d05(value_618, False)
                                        _roots.operands[-1].append(value_619)
                                        value_620 = _Cell(value_619)
                                        _roots.operands[-1].append(value_620)
                                        value_621 = local_t2p_l22317_804578d167_616.get()
                                        _roots.operands[-1].append(value_621)
                                        value_622 = _storage._copy_37f69ecb266d05(value_621, False)
                                        _roots.operands[-1].append(value_622)
                                        value_623 = _Cell(value_622)
                                        _roots.operands[-1].append(value_623)
                                        value_624 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_620, value_623)
                                        _roots.operands[-1].append(value_624)
                                        local_t2p_l22318_503f2aabbd_624 = _roots.bind(_Cell(value_624))
                                    value_626 = local_t2p_l22318_503f2aabbd_624.get()
                                    _roots.operands[-1].append(value_626)
                                    value_627 = _storage._copy_37f69ecb266d05(value_626, False)
                                    _roots.operands[-1].append(value_627)
                                    value_628 = _Cell(value_627)
                                    _roots.operands[-1].append(value_628)
                                    value_629 = local_t2p_l22316_632c41ec0d_608.get()
                                    _roots.operands[-1].append(value_629)
                                    value_630 = _storage._copy_37f69ecb266d05(value_629, False)
                                    _roots.operands[-1].append(value_630)
                                    value_631 = _Cell(value_630)
                                    _roots.operands[-1].append(value_631)
                                    value_632 = local_t2p_l22317_804578d167_616.get()
                                    _roots.operands[-1].append(value_632)
                                    value_633 = _storage._copy_37f69ecb266d05(value_632, False)
                                    _roots.operands[-1].append(value_633)
                                    value_634 = _Cell(value_633)
                                    _roots.operands[-1].append(value_634)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_635 = local_t2p_l22272_cd744ba7a6_3.get()
                                            value_636 = _storage._copy_37f69ecb266d05(value_635, False)
                                            value_637 = _Cell(value_636)
                                            value_638 = _Vector([value_637], 1)
                                            local_t2p_l22319_904a5fa0e4_638 = _roots.bind(_Cell(value_638))
                                        finally:
                                            _roots.heap.poll()
                                        value_640 = _roots.keep(local_t2p_l22319_904a5fa0e4_638)
                                        value_641 = _roots.keep(value_640)
                                    value_642 = _Cell(value_641)
                                    _roots.operands[-1].append(value_642)
                                    value_643 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_628, value_631, value_634, value_642)
                                    _roots.operands[-1].append(value_643)
                                    value_644 = _roots.keep(value_643)
                                value_645 = _Cell(value_644)
                                _roots.operands[-1].append(value_645)
                                value_646 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_605, value_645)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_647 = local_t2p_l22293_c65bcbca02_279.get()
                                        _roots.operands[-1].append(value_647)
                                        value_648 = _Cell(value_647)
                                        _roots.operands[-1].append(value_648)
                                        value_649 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_648)
                                        _roots.operands[-1].append(value_649)
                                        value_650 = _Cell(value_649)
                                        _roots.operands[-1].append(value_650)
                                        value_651 = _Cell("Object")
                                        _roots.operands[-1].append(value_651)
                                        value_652 = _Cell(True)
                                        _roots.operands[-1].append(value_652)
                                        value_653 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_651, value_652)
                                        _roots.operands[-1].append(value_653)
                                        value_654 = _Cell(value_653)
                                        _roots.operands[-1].append(value_654)
                                        value_655 = _Cell("prototype")
                                        _roots.operands[-1].append(value_655)
                                        value_656 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_654, value_655)
                                        _roots.operands[-1].append(value_656)
                                        value_657 = _Cell(value_656)
                                        _roots.operands[-1].append(value_657)
                                        value_658 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_650, value_657)
                                        value_659 = _roots.keep(not (value_658))
                                        value_660 = value_659
                                        value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_660,))
                                        _roots.operands[-1].append(value_661)
                                        local_t2p_l22320_5f8c858bb6_661 = _roots.bind(_Cell(value_661))
                                    value_663 = local_t2p_l22320_5f8c858bb6_661.get()
                                    _roots.operands[-1].append(value_663)
                                    value_664 = _storage._copy_37f69ecb266d05(value_663, False)
                                    _roots.operands[-1].append(value_664)
                                    value_665 = _Cell(value_664)
                                    _roots.operands[-1].append(value_665)
                                    value_666 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_665)
                                    if value_666:
                                        value_668 = local_t2p_l22293_c65bcbca02_279.get()
                                        _roots.operands[-1].append(value_668)
                                        value_669 = _Cell(value_668)
                                        _roots.operands[-1].append(value_669)
                                        value_670 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_669)
                                        _roots.operands[-1].append(value_670)
                                        value_671 = _Cell(value_670)
                                        _roots.operands[-1].append(value_671)
                                        value_672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                        _roots.operands[-1].append(value_672)
                                        value_673 = _Cell(value_672)
                                        _roots.operands[-1].append(value_673)
                                        value_674 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_671, value_673)
                                        value_675 = _roots.keep(not (value_674))
                                        value_676 = value_675
                                        value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_676,))
                                        _roots.operands[-1].append(value_677)
                                        value_667 = value_677
                                    else:
                                        value_678 = local_t2p_l22320_5f8c858bb6_661.get()
                                        _roots.operands[-1].append(value_678)
                                        value_679 = _storage._copy_37f69ecb266d05(value_678, False)
                                        _roots.operands[-1].append(value_679)
                                        value_667 = value_679
                                    value_680 = _roots.keep(value_667)
                                value_681 = _Cell(value_680)
                                _roots.operands[-1].append(value_681)
                                value_682 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_681)
                                if value_682:
                                    with _roots.heap.statement_context:
                                        value_683 = False
                                        value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_683,))
                                        _roots.operands[-1].append(value_684)
                                        raise _Return(value_684)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_685():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_686 = _Cell("Reflect")
                                                    _roots.operands[-1].append(value_686)
                                                    value_687 = _Cell(True)
                                                    _roots.operands[-1].append(value_687)
                                                    value_688 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_686, value_687)
                                                    _roots.operands[-1].append(value_688)
                                                    local_t2p_l22321_7e876713bb_688 = _roots.bind(_Cell(value_688))
                                                with _roots.heap.statement_context:
                                                    value_690 = local_t2p_l22321_7e876713bb_688.get()
                                                    _roots.operands[-1].append(value_690)
                                                    value_691 = _storage._copy_37f69ecb266d05(value_690, False)
                                                    _roots.operands[-1].append(value_691)
                                                    value_692 = _Cell(value_691)
                                                    _roots.operands[-1].append(value_692)
                                                    value_693 = "ownKeys"
                                                    value_694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_693,))
                                                    _roots.operands[-1].append(value_694)
                                                    value_695 = _Cell(value_694)
                                                    _roots.operands[-1].append(value_695)
                                                    value_696 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_692, value_695)
                                                    _roots.operands[-1].append(value_696)
                                                    local_t2p_l22322_73d34bd7b1_696 = _roots.bind(_Cell(value_696))
                                                with _roots.heap.statement_context:
                                                    value_698 = local_t2p_l22321_7e876713bb_688.get()
                                                    _roots.operands[-1].append(value_698)
                                                    value_699 = _storage._copy_37f69ecb266d05(value_698, False)
                                                    _roots.operands[-1].append(value_699)
                                                    value_700 = _Cell(value_699)
                                                    _roots.operands[-1].append(value_700)
                                                    value_701 = local_t2p_l22322_73d34bd7b1_696.get()
                                                    _roots.operands[-1].append(value_701)
                                                    value_702 = _storage._copy_37f69ecb266d05(value_701, False)
                                                    _roots.operands[-1].append(value_702)
                                                    value_703 = _Cell(value_702)
                                                    _roots.operands[-1].append(value_703)
                                                    value_704 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_700, value_703)
                                                    _roots.operands[-1].append(value_704)
                                                    local_t2p_l22323_e5b801f479_704 = _roots.bind(_Cell(value_704))
                                                value_706 = local_t2p_l22323_e5b801f479_704.get()
                                                _roots.operands[-1].append(value_706)
                                                value_707 = _storage._copy_37f69ecb266d05(value_706, False)
                                                _roots.operands[-1].append(value_707)
                                                value_708 = _Cell(value_707)
                                                _roots.operands[-1].append(value_708)
                                                value_709 = local_t2p_l22321_7e876713bb_688.get()
                                                _roots.operands[-1].append(value_709)
                                                value_710 = _storage._copy_37f69ecb266d05(value_709, False)
                                                _roots.operands[-1].append(value_710)
                                                value_711 = _Cell(value_710)
                                                _roots.operands[-1].append(value_711)
                                                value_712 = local_t2p_l22322_73d34bd7b1_696.get()
                                                _roots.operands[-1].append(value_712)
                                                value_713 = _storage._copy_37f69ecb266d05(value_712, False)
                                                _roots.operands[-1].append(value_713)
                                                value_714 = _Cell(value_713)
                                                _roots.operands[-1].append(value_714)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_715 = local_t2p_l22272_cd744ba7a6_3.get()
                                                        value_716 = _storage._copy_37f69ecb266d05(value_715, False)
                                                        value_717 = _Cell(value_716)
                                                        value_718 = _Vector([value_717], 1)
                                                        local_t2p_l22324_89e3fbf2a0_718 = _roots.bind(_Cell(value_718))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_720 = _roots.keep(local_t2p_l22324_89e3fbf2a0_718)
                                                    value_721 = _roots.keep(value_720)
                                                value_722 = _Cell(value_721)
                                                _roots.operands[-1].append(value_722)
                                                value_723 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_708, value_711, value_714, value_722)
                                                _roots.operands[-1].append(value_723)
                                                value_724 = _roots.keep(value_723)
                                            return value_724
                                        value_725 = _roots.keep(value_685())
                                        value_726 = _Cell(value_725)
                                        _roots.operands[-1].append(value_726)
                                        value_727 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_726)
                                        _roots.operands[-1].append(value_727)
                                        local_t2p_l22325_82e87397a3_727 = _roots.bind(_Cell(value_727))
                                    with _roots.heap.statement_context:
                                        value_729 = local_t2p_l22325_82e87397a3_727.get()
                                        _roots.operands[-1].append(value_729)
                                        value_730 = _storage._copy_37f69ecb266d05(value_729, False)
                                        _roots.operands[-1].append(value_730)
                                        value_731 = _Cell(value_730)
                                        _roots.operands[-1].append(value_731)
                                        value_732 = _Cell(0.0)
                                        _roots.operands[-1].append(value_732)
                                        value_733 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_731, value_732)
                                        local_t2p_l22326_4dfb41aa66_733 = value_733
                                    with _roots.heap.statement_context:
                                        value_735 = _roots.keep(None)
                                        try:
                                            try:
                                                def value_737():
                                                    nonlocal local_t2p_l22326_4dfb41aa66_733
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_738 = local_t2p_l22326_4dfb41aa66_733
                                                                value_739 = value_738 >= 0.0
                                                                value_740 = value_739
                                                            finally:
                                                                _roots.heap.poll()
                                                            if not value_740:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_741 = local_t2p_l22325_82e87397a3_727.get()
                                                                        _roots.operands[-1].append(value_741)
                                                                        value_742 = _storage._copy_37f69ecb266d05(value_741, False)
                                                                        _roots.operands[-1].append(value_742)
                                                                        value_743 = _Cell(value_742)
                                                                        _roots.operands[-1].append(value_743)
                                                                        value_744 = local_t2p_l22326_4dfb41aa66_733
                                                                        value_745 = _Cell(value_744)
                                                                        _roots.operands[-1].append(value_745)
                                                                        value_746 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_743, value_745)
                                                                        _roots.operands[-1].append(value_746)
                                                                        local_t2p_l22327_c485c30326_746 = _roots.bind(_Cell(value_746))
                                                                    with _roots.heap.statement_context:
                                                                        value_748 = _Cell("descriptor")
                                                                        _roots.operands[-1].append(value_748)
                                                                        value_749 = _Cell(False)
                                                                        _roots.operands[-1].append(value_749)
                                                                        value_750 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_748, value_749)
                                                                        _roots.operands[-1].append(value_750)
                                                                        local_t2p_l22328_1acb2a36a7_750 = _roots.bind(_Cell(value_750))
                                                                    with _roots.heap.statement_context:
                                                                        value_752 = local_t2p_l22327_c485c30326_746.get()
                                                                        _roots.operands[-1].append(value_752)
                                                                        value_753 = _storage._copy_37f69ecb266d05(value_752, False)
                                                                        _roots.operands[-1].append(value_753)
                                                                        value_754 = _Cell(value_753)
                                                                        _roots.operands[-1].append(value_754)
                                                                        value_755 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_754)
                                                                        value_756 = value_755
                                                                        value_757 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_756,))
                                                                        _roots.operands[-1].append(value_757)
                                                                        value_758 = _Cell(value_757)
                                                                        _roots.operands[-1].append(value_758)
                                                                        value_759 = "string"
                                                                        value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_759,))
                                                                        _roots.operands[-1].append(value_760)
                                                                        value_761 = _Cell(value_760)
                                                                        _roots.operands[-1].append(value_761)
                                                                        value_762 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_758, value_761)
                                                                        value_763 = _roots.keep(not (value_762))
                                                                        value_764 = value_763
                                                                        value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_764,))
                                                                        _roots.operands[-1].append(value_765)
                                                                        value_766 = _Cell(value_765)
                                                                        _roots.operands[-1].append(value_766)
                                                                        value_767 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_766)
                                                                        if value_767:
                                                                            with _roots.heap.statement_context:
                                                                                value_768 = False
                                                                                value_769 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_768,))
                                                                                _roots.operands[-1].append(value_769)
                                                                                raise _Return(value_769)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_770 = local_t2p_l22328_1acb2a36a7_750.get()
                                                                        _roots.operands[-1].append(value_770)
                                                                        value_771 = _Cell(value_770)
                                                                        _roots.operands[-1].append(value_771)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_772 = _Cell("Object")
                                                                                _roots.operands[-1].append(value_772)
                                                                                value_773 = _Cell(True)
                                                                                _roots.operands[-1].append(value_773)
                                                                                value_774 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_772, value_773)
                                                                                _roots.operands[-1].append(value_774)
                                                                                local_t2p_l22329_f7c8f76a12_774 = _roots.bind(_Cell(value_774))
                                                                            with _roots.heap.statement_context:
                                                                                value_776 = local_t2p_l22329_f7c8f76a12_774.get()
                                                                                _roots.operands[-1].append(value_776)
                                                                                value_777 = _storage._copy_37f69ecb266d05(value_776, False)
                                                                                _roots.operands[-1].append(value_777)
                                                                                value_778 = _Cell(value_777)
                                                                                _roots.operands[-1].append(value_778)
                                                                                value_779 = "getOwnPropertyDescriptor"
                                                                                value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_779,))
                                                                                _roots.operands[-1].append(value_780)
                                                                                value_781 = _Cell(value_780)
                                                                                _roots.operands[-1].append(value_781)
                                                                                value_782 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_778, value_781)
                                                                                _roots.operands[-1].append(value_782)
                                                                                local_t2p_l22330_96f171a960_782 = _roots.bind(_Cell(value_782))
                                                                            with _roots.heap.statement_context:
                                                                                value_784 = local_t2p_l22329_f7c8f76a12_774.get()
                                                                                _roots.operands[-1].append(value_784)
                                                                                value_785 = _storage._copy_37f69ecb266d05(value_784, False)
                                                                                _roots.operands[-1].append(value_785)
                                                                                value_786 = _Cell(value_785)
                                                                                _roots.operands[-1].append(value_786)
                                                                                value_787 = local_t2p_l22330_96f171a960_782.get()
                                                                                _roots.operands[-1].append(value_787)
                                                                                value_788 = _storage._copy_37f69ecb266d05(value_787, False)
                                                                                _roots.operands[-1].append(value_788)
                                                                                value_789 = _Cell(value_788)
                                                                                _roots.operands[-1].append(value_789)
                                                                                value_790 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_786, value_789)
                                                                                _roots.operands[-1].append(value_790)
                                                                                local_t2p_l22331_3dfc7fbb15_790 = _roots.bind(_Cell(value_790))
                                                                            value_792 = local_t2p_l22331_3dfc7fbb15_790.get()
                                                                            _roots.operands[-1].append(value_792)
                                                                            value_793 = _storage._copy_37f69ecb266d05(value_792, False)
                                                                            _roots.operands[-1].append(value_793)
                                                                            value_794 = _Cell(value_793)
                                                                            _roots.operands[-1].append(value_794)
                                                                            value_795 = local_t2p_l22329_f7c8f76a12_774.get()
                                                                            _roots.operands[-1].append(value_795)
                                                                            value_796 = _storage._copy_37f69ecb266d05(value_795, False)
                                                                            _roots.operands[-1].append(value_796)
                                                                            value_797 = _Cell(value_796)
                                                                            _roots.operands[-1].append(value_797)
                                                                            value_798 = local_t2p_l22330_96f171a960_782.get()
                                                                            _roots.operands[-1].append(value_798)
                                                                            value_799 = _storage._copy_37f69ecb266d05(value_798, False)
                                                                            _roots.operands[-1].append(value_799)
                                                                            value_800 = _Cell(value_799)
                                                                            _roots.operands[-1].append(value_800)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_801 = local_t2p_l22272_cd744ba7a6_3.get()
                                                                                    value_802 = _storage._copy_37f69ecb266d05(value_801, False)
                                                                                    value_803 = _Cell(value_802)
                                                                                    value_804 = local_t2p_l22327_c485c30326_746.get()
                                                                                    value_805 = _storage._copy_37f69ecb266d05(value_804, False)
                                                                                    value_806 = _Cell(value_805)
                                                                                    value_807 = _Vector([value_803, value_806], 2)
                                                                                    local_t2p_l22332_97f4ef93a3_807 = _roots.bind(_Cell(value_807))
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                                value_809 = _roots.keep(local_t2p_l22332_97f4ef93a3_807)
                                                                                value_810 = _roots.keep(value_809)
                                                                            value_811 = _Cell(value_810)
                                                                            _roots.operands[-1].append(value_811)
                                                                            value_812 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_794, value_797, value_800, value_811)
                                                                            _roots.operands[-1].append(value_812)
                                                                            value_813 = _roots.keep(value_812)
                                                                        value_814 = _Cell(value_813)
                                                                        _roots.operands[-1].append(value_814)
                                                                        value_815 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_771, value_814)
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_816 = local_t2p_l22328_1acb2a36a7_750.get()
                                                                                        _roots.operands[-1].append(value_816)
                                                                                        value_817 = _Cell(value_816)
                                                                                        _roots.operands[-1].append(value_817)
                                                                                        value_818 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_817)
                                                                                        _roots.operands[-1].append(value_818)
                                                                                        local_t2p_l22333_c6d5000c93_818 = _roots.bind(_Cell(value_818))
                                                                                    value_820 = local_t2p_l22333_c6d5000c93_818.get()
                                                                                    _roots.operands[-1].append(value_820)
                                                                                    value_821 = _storage._read_tag_37f69ecb266d05(value_820, _roots.operands[-1])
                                                                                    value_822 = value_821 == 0
                                                                                    value_823 = value_822
                                                                                    if not value_822:
                                                                                        value_824 = local_t2p_l22333_c6d5000c93_818.get()
                                                                                        _roots.operands[-1].append(value_824)
                                                                                        value_825 = _storage._read_tag_37f69ecb266d05(value_824, _roots.operands[-1])
                                                                                        value_826 = value_825 == 1
                                                                                        value_823 = value_826
                                                                                    if value_823:
                                                                                        value_828 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                                                        _roots.operands[-1].append(value_828)
                                                                                        value_827 = value_828
                                                                                    else:
                                                                                        value_829 = local_t2p_l22333_c6d5000c93_818.get()
                                                                                        _roots.operands[-1].append(value_829)
                                                                                        value_830 = _storage._copy_37f69ecb266d05(value_829, False)
                                                                                        _roots.operands[-1].append(value_830)
                                                                                        value_831 = _Cell(value_830)
                                                                                        _roots.operands[-1].append(value_831)
                                                                                        value_832 = _Cell("enumerable")
                                                                                        _roots.operands[-1].append(value_832)
                                                                                        value_833 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_831, value_832)
                                                                                        _roots.operands[-1].append(value_833)
                                                                                        value_827 = value_833
                                                                                    value_834 = _roots.keep(value_827)
                                                                                value_835 = _Cell(value_834)
                                                                                _roots.operands[-1].append(value_835)
                                                                                value_836 = True
                                                                                value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_836,))
                                                                                _roots.operands[-1].append(value_837)
                                                                                value_838 = _Cell(value_837)
                                                                                _roots.operands[-1].append(value_838)
                                                                                value_839 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_835, value_838)
                                                                                value_840 = _roots.keep(not (value_839))
                                                                                value_841 = value_840
                                                                                value_842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_841,))
                                                                                _roots.operands[-1].append(value_842)
                                                                                local_t2p_l22334_7b8f8682db_842 = _roots.bind(_Cell(value_842))
                                                                            value_844 = local_t2p_l22334_7b8f8682db_842.get()
                                                                            _roots.operands[-1].append(value_844)
                                                                            value_845 = _storage._copy_37f69ecb266d05(value_844, False)
                                                                            _roots.operands[-1].append(value_845)
                                                                            value_846 = _Cell(value_845)
                                                                            _roots.operands[-1].append(value_846)
                                                                            value_847 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_846)
                                                                            if value_847:
                                                                                value_849 = local_t2p_l22334_7b8f8682db_842.get()
                                                                                _roots.operands[-1].append(value_849)
                                                                                value_850 = _storage._copy_37f69ecb266d05(value_849, False)
                                                                                _roots.operands[-1].append(value_850)
                                                                                value_848 = value_850
                                                                            else:
                                                                                value_851 = _Cell("t2p_main_packages_typert_protocol_src_json_value_ts:976")
                                                                                _roots.operands[-1].append(value_851)
                                                                                value_852 = _Cell("visitJsonValue")
                                                                                _roots.operands[-1].append(value_852)
                                                                                value_853 = _Cell(2.0)
                                                                                _roots.operands[-1].append(value_853)
                                                                                value_854 = _Cell("")
                                                                                _roots.operands[-1].append(value_854)
                                                                                value_855 = _Cell(True)
                                                                                _roots.operands[-1].append(value_855)
                                                                                value_856 = _Cell(True)
                                                                                _roots.operands[-1].append(value_856)
                                                                                def value_857():
                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                        return fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                    def clone():
                                                                                        return value_857()
                                                                                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e), (state, ))
                                                                                value_858 = _roots.keep(value_857())
                                                                                value_859 = _Cell(value_858)
                                                                                _roots.operands[-1].append(value_859)
                                                                                value_860 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_851, value_852, value_853, value_854, value_855, value_856, value_859)
                                                                                _roots.operands[-1].append(value_860)
                                                                                value_861 = _Cell(value_860)
                                                                                _roots.operands[-1].append(value_861)
                                                                                value_862 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                                                _roots.operands[-1].append(value_862)
                                                                                value_863 = _Cell(value_862)
                                                                                _roots.operands[-1].append(value_863)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_864 = _Cell("Reflect")
                                                                                                _roots.operands[-1].append(value_864)
                                                                                                value_865 = _Cell(True)
                                                                                                _roots.operands[-1].append(value_865)
                                                                                                value_866 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_864, value_865)
                                                                                                _roots.operands[-1].append(value_866)
                                                                                                local_t2p_l22335_7aa0923ed2_866 = _roots.bind(_Cell(value_866))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_868 = local_t2p_l22335_7aa0923ed2_866.get()
                                                                                                _roots.operands[-1].append(value_868)
                                                                                                value_869 = _storage._copy_37f69ecb266d05(value_868, False)
                                                                                                _roots.operands[-1].append(value_869)
                                                                                                value_870 = _Cell(value_869)
                                                                                                _roots.operands[-1].append(value_870)
                                                                                                value_871 = "get"
                                                                                                value_872 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_871,))
                                                                                                _roots.operands[-1].append(value_872)
                                                                                                value_873 = _Cell(value_872)
                                                                                                _roots.operands[-1].append(value_873)
                                                                                                value_874 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_870, value_873)
                                                                                                _roots.operands[-1].append(value_874)
                                                                                                local_t2p_l22336_612d6e2c7c_874 = _roots.bind(_Cell(value_874))
                                                                                            with _roots.heap.statement_context:
                                                                                                value_876 = local_t2p_l22335_7aa0923ed2_866.get()
                                                                                                _roots.operands[-1].append(value_876)
                                                                                                value_877 = _storage._copy_37f69ecb266d05(value_876, False)
                                                                                                _roots.operands[-1].append(value_877)
                                                                                                value_878 = _Cell(value_877)
                                                                                                _roots.operands[-1].append(value_878)
                                                                                                value_879 = local_t2p_l22336_612d6e2c7c_874.get()
                                                                                                _roots.operands[-1].append(value_879)
                                                                                                value_880 = _storage._copy_37f69ecb266d05(value_879, False)
                                                                                                _roots.operands[-1].append(value_880)
                                                                                                value_881 = _Cell(value_880)
                                                                                                _roots.operands[-1].append(value_881)
                                                                                                value_882 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_878, value_881)
                                                                                                _roots.operands[-1].append(value_882)
                                                                                                local_t2p_l22337_78df946cc1_882 = _roots.bind(_Cell(value_882))
                                                                                            value_884 = local_t2p_l22337_78df946cc1_882.get()
                                                                                            _roots.operands[-1].append(value_884)
                                                                                            value_885 = _storage._copy_37f69ecb266d05(value_884, False)
                                                                                            _roots.operands[-1].append(value_885)
                                                                                            value_886 = _Cell(value_885)
                                                                                            _roots.operands[-1].append(value_886)
                                                                                            value_887 = local_t2p_l22335_7aa0923ed2_866.get()
                                                                                            _roots.operands[-1].append(value_887)
                                                                                            value_888 = _storage._copy_37f69ecb266d05(value_887, False)
                                                                                            _roots.operands[-1].append(value_888)
                                                                                            value_889 = _Cell(value_888)
                                                                                            _roots.operands[-1].append(value_889)
                                                                                            value_890 = local_t2p_l22336_612d6e2c7c_874.get()
                                                                                            _roots.operands[-1].append(value_890)
                                                                                            value_891 = _storage._copy_37f69ecb266d05(value_890, False)
                                                                                            _roots.operands[-1].append(value_891)
                                                                                            value_892 = _Cell(value_891)
                                                                                            _roots.operands[-1].append(value_892)
                                                                                            def value_893():
                                                                                                nonlocal local_t2p_l22326_4dfb41aa66_733
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_894 = local_t2p_l22272_cd744ba7a6_3.get()
                                                                                                        value_895 = _storage._copy_37f69ecb266d05(value_894, False)
                                                                                                        value_896 = _Cell(value_895)
                                                                                                        value_897 = local_t2p_l22327_c485c30326_746.get()
                                                                                                        value_898 = _storage._copy_37f69ecb266d05(value_897, False)
                                                                                                        value_899 = _Cell(value_898)
                                                                                                        value_900 = _Vector([value_896, value_899], 2)
                                                                                                        local_t2p_l22338_4d92dc2afa_900 = _roots.bind(_Cell(value_900))
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                    value_902 = _roots.keep(local_t2p_l22338_4d92dc2afa_900)
                                                                                                    value_903 = _roots.keep(value_902)
                                                                                                return value_903
                                                                                            value_904 = _roots.keep(value_893())
                                                                                            value_905 = _Cell(value_904)
                                                                                            _roots.operands[-1].append(value_905)
                                                                                            value_906 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_886, value_889, value_892, value_905)
                                                                                            _roots.operands[-1].append(value_906)
                                                                                            value_907 = _roots.keep(value_906)
                                                                                        value_908 = _Cell(value_907)
                                                                                        _roots.operands[-1].append(value_908)
                                                                                        value_909 = local_t2p_l22273_63bd795d82_4.get()
                                                                                        _roots.operands[-1].append(value_909)
                                                                                        value_910 = _storage._copy_37f69ecb266d05(value_909, False)
                                                                                        _roots.operands[-1].append(value_910)
                                                                                        value_911 = _Cell(value_910)
                                                                                        _roots.operands[-1].append(value_911)
                                                                                        value_912 = _roots.keep(_Vector([value_908, value_911], 2))
                                                                                        local_t2p_l22339_54a2eb7b2e_912 = _roots.bind(_Cell(value_912))
                                                                                    value_914 = _roots.keep(local_t2p_l22339_54a2eb7b2e_912)
                                                                                    value_915 = _roots.keep(value_914)
                                                                                value_916 = _Cell(value_915)
                                                                                _roots.operands[-1].append(value_916)
                                                                                value_917 = _Cell("visitJsonValue")
                                                                                _roots.operands[-1].append(value_917)
                                                                                value_918 = _Cell(True)
                                                                                _roots.operands[-1].append(value_918)
                                                                                value_919 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_861, value_863, value_916, value_917, value_918)
                                                                                _roots.operands[-1].append(value_919)
                                                                                value_920 = _Cell(value_919)
                                                                                _roots.operands[-1].append(value_920)
                                                                                value_921 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_920)
                                                                                value_922 = _roots.keep(not (value_921))
                                                                                value_923 = value_922
                                                                                value_924 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_923,))
                                                                                _roots.operands[-1].append(value_924)
                                                                                value_848 = value_924
                                                                            value_925 = _roots.keep(value_848)
                                                                        value_926 = _Cell(value_925)
                                                                        _roots.operands[-1].append(value_926)
                                                                        value_927 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_926)
                                                                        if value_927:
                                                                            with _roots.heap.statement_context:
                                                                                value_928 = False
                                                                                value_929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_928,))
                                                                                _roots.operands[-1].append(value_929)
                                                                                raise _Return(value_929)
                                                                        else:
                                                                            pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_930 = local_t2p_l22325_82e87397a3_727.get()
                                                                    _roots.operands[-1].append(value_930)
                                                                    value_931 = _storage._copy_37f69ecb266d05(value_930, False)
                                                                    _roots.operands[-1].append(value_931)
                                                                    value_932 = _Cell(value_931)
                                                                    _roots.operands[-1].append(value_932)
                                                                    value_933 = local_t2p_l22326_4dfb41aa66_733
                                                                    value_934 = value_933 + 1.0
                                                                    value_935 = _Cell(value_934)
                                                                    _roots.operands[-1].append(value_935)
                                                                    value_936 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_932, value_935)
                                                                    local_t2p_l22326_4dfb41aa66_733 = value_936
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_737()
                                            except _Thrown as value_736:
                                                if value_736.type_key == "_exception_37f69ecb266d05":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l22340_737bd46f94_936 = _roots.bind(_Cell(value_736.value))
                                                        with _roots.heap.statement_context:
                                                            value_938 = _roots.keep(None)
                                                            try:
                                                                try:
                                                                    def value_940():
                                                                        nonlocal local_t2p_l22326_4dfb41aa66_733
                                                                        with _roots.heap.statement_context:
                                                                            value_941 = local_t2p_l22325_82e87397a3_727.get()
                                                                            _roots.operands[-1].append(value_941)
                                                                            value_942 = _storage._copy_37f69ecb266d05(value_941, False)
                                                                            _roots.operands[-1].append(value_942)
                                                                            value_943 = _Cell(value_942)
                                                                            _roots.operands[-1].append(value_943)
                                                                            value_944 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_943)
                                                                    value_940()
                                                                except _Thrown as value_939:
                                                                    if value_939.type_key == "_exception_37f69ecb266d05":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l22341_51c4007952_944 = _roots.bind(_Cell(value_939.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_939:
                                                                value_938 = value_939
                                                            if not isinstance(value_938, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_938):
                                                                        pass
                                                                except BaseException as value_939:
                                                                    value_938 = value_939
                                                            if value_938 is not None:
                                                                raise value_938
                                                        with _roots.heap.statement_context:
                                                            value_946 = local_t2p_l22340_737bd46f94_936.get()
                                                            _roots.operands[-1].append(value_946)
                                                            value_947 = _storage._copy_37f69ecb266d05(value_946, False)
                                                            _roots.operands[-1].append(value_947)
                                                            raise _Thrown("_exception_37f69ecb266d05", value_947, True)
                                                else:
                                                    raise
                                        except BaseException as value_736:
                                            value_735 = value_736
                                        if not isinstance(value_735, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_735):
                                                    def value_948():
                                                        nonlocal local_t2p_l22326_4dfb41aa66_733
                                                        with _roots.heap.statement_context:
                                                            value_949 = local_t2p_l22325_82e87397a3_727.get()
                                                            _roots.operands[-1].append(value_949)
                                                            value_950 = _storage._copy_37f69ecb266d05(value_949, False)
                                                            _roots.operands[-1].append(value_950)
                                                            value_951 = _Cell(value_950)
                                                            _roots.operands[-1].append(value_951)
                                                            value_952 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_951)
                                                    value_948()
                                            except BaseException as value_736:
                                                value_735 = value_736
                                        if value_735 is not None:
                                            raise value_735
                            with _roots.heap.statement_context:
                                value_953 = True
                                value_954 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_953,))
                                _roots.operands[-1].append(value_954)
                                raise _Return(value_954)
                    except _Thrown as value_276:
                        raise
                except BaseException as value_276:
                    value_275 = value_276
                if not isinstance(value_275, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_275):
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_955 = local_t2p_l22273_63bd795d82_4.get()
                                        value_956 = _storage._copy_37f69ecb266d05(value_955, False)
                                        local_t2p_l22342_6a8671886c_956 = _roots.bind(_Cell(value_956))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_958 = local_t2p_l22342_6a8671886c_956.get()
                                        _roots.operands[-1].append(value_958)
                                        value_959 = _storage._copy_37f69ecb266d05(value_958, False)
                                        _roots.operands[-1].append(value_959)
                                        value_960 = _Cell(value_959)
                                        _roots.operands[-1].append(value_960)
                                        value_961 = "delete"
                                        value_962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_961,))
                                        _roots.operands[-1].append(value_962)
                                        value_963 = _Cell(value_962)
                                        _roots.operands[-1].append(value_963)
                                        value_964 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_960, value_963)
                                        _roots.operands[-1].append(value_964)
                                        local_t2p_l22343_9b94f047a0_964 = _roots.bind(_Cell(value_964))
                                    with _roots.heap.statement_context:
                                        value_966 = local_t2p_l22342_6a8671886c_956.get()
                                        _roots.operands[-1].append(value_966)
                                        value_967 = _storage._copy_37f69ecb266d05(value_966, False)
                                        _roots.operands[-1].append(value_967)
                                        value_968 = _Cell(value_967)
                                        _roots.operands[-1].append(value_968)
                                        value_969 = local_t2p_l22343_9b94f047a0_964.get()
                                        _roots.operands[-1].append(value_969)
                                        value_970 = _storage._copy_37f69ecb266d05(value_969, False)
                                        _roots.operands[-1].append(value_970)
                                        value_971 = _Cell(value_970)
                                        _roots.operands[-1].append(value_971)
                                        value_972 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_968, value_971)
                                        _roots.operands[-1].append(value_972)
                                        local_t2p_l22344_0b99035c13_972 = _roots.bind(_Cell(value_972))
                                    value_974 = local_t2p_l22344_0b99035c13_972.get()
                                    _roots.operands[-1].append(value_974)
                                    value_975 = _storage._copy_37f69ecb266d05(value_974, False)
                                    _roots.operands[-1].append(value_975)
                                    value_976 = _Cell(value_975)
                                    _roots.operands[-1].append(value_976)
                                    value_977 = local_t2p_l22342_6a8671886c_956.get()
                                    _roots.operands[-1].append(value_977)
                                    value_978 = _storage._copy_37f69ecb266d05(value_977, False)
                                    _roots.operands[-1].append(value_978)
                                    value_979 = _Cell(value_978)
                                    _roots.operands[-1].append(value_979)
                                    value_980 = local_t2p_l22343_9b94f047a0_964.get()
                                    _roots.operands[-1].append(value_980)
                                    value_981 = _storage._copy_37f69ecb266d05(value_980, False)
                                    _roots.operands[-1].append(value_981)
                                    value_982 = _Cell(value_981)
                                    _roots.operands[-1].append(value_982)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_983 = local_t2p_l22272_cd744ba7a6_3.get()
                                            value_984 = _storage._copy_37f69ecb266d05(value_983, False)
                                            value_985 = _Cell(value_984)
                                            value_986 = _Vector([value_985], 1)
                                            local_t2p_l22345_47f48c7093_986 = _roots.bind(_Cell(value_986))
                                        finally:
                                            _roots.heap.poll()
                                        value_988 = _roots.keep(local_t2p_l22345_47f48c7093_986)
                                        value_989 = _roots.keep(value_988)
                                    value_990 = _Cell(value_989)
                                    _roots.operands[-1].append(value_990)
                                    value_991 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_976, value_979, value_982, value_990)
                                    _roots.operands[-1].append(value_991)
                                    value_992 = _roots.keep(value_991)
                    except BaseException as value_276:
                        value_275 = value_276
                if value_275 is not None:
                    raise value_275
            with _roots.heap.statement_context:
                value_993 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_993)
                raise _Return(value_993)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_packages_typert_protocol_src_js_a5eb9c6e4b(state) -> None:
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_a5eb9c6e4b"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_packages_typert_protocol_src_js_16bf0de3fe(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_16bf0de3fe"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l22346_9fe9d96101_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l22346_9fe9d96101_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_83900f3673 = False
def fn_t2p_main_packages_typert_protocol_src_js_83900f3673(state) -> None:
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_83900f3673"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_83900f3673, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_83900f3673:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_packages_typert_protocol_src_js_83900f3673 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_4281e04e95 = False
def fn_t2p_main_packages_typert_protocol_src_js_4281e04e95(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_4281e04e95"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_4281e04e95, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_4281e04e95:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_packages_typert_protocol_src_js_4281e04e95 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("isRemoteJsonValue")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("isRemoteJsonValue_408")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("isRemoteUplinkItem")
                _roots.operands[-1].append(value_10)
                value_11 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("isRemoteUplinkItem_861")
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4(state)
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_10, value_12, value_13, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l22347_738dab586b_19 = _roots.bind(_Cell(value_19))
            try:
                value_21 = local_t2p_l22347_738dab586b_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_packages_typert_protocol_src_js_8187a6dc34(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_8187a6dc34"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l22348_6efe774898_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l22348_6efe774898_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e = False
def fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e(state, local_t2p_l22349_0c8aacc6b9_0, local_t2p_l22350_0409c2ff03_1, local_t2p_l22351_d0c8977ecf_2, local_t2p_l22352_cf4d24e056_3):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e, unit_978244ecfe9e
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_packages_typert_protocol_src_js_5d83f2106e = True
    with state._heap.frame(state, (local_t2p_l22349_0c8aacc6b9_0, local_t2p_l22350_0409c2ff03_1, local_t2p_l22351_d0c8977ecf_2, local_t2p_l22352_cf4d24e056_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l22350_0409c2ff03_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l22352_cf4d24e056_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l22349_0c8aacc6b9_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l22352_cf4d24e056_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l22352_cf4d24e056_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(1.0)
                _roots.operands[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_main_packages_typert_protocol_src_js_82cfb52976(state, value_7, value_9, value_12, value_17, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_d089b04107 = False
def fn_t2p_main_packages_typert_protocol_src_js_d089b04107(state, local_t2p_l22353_a264cf3bb7_0, local_t2p_l22354_194c986482_1, local_t2p_l22355_4a44226f21_2, local_t2p_l22356_1c88e89fb9_3):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_d089b04107"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_d089b04107, unit_978244ecfe9e
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_d089b04107:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_packages_typert_protocol_src_js_d089b04107 = True
    with state._heap.frame(state, (local_t2p_l22353_a264cf3bb7_0, local_t2p_l22354_194c986482_1, local_t2p_l22355_4a44226f21_2, local_t2p_l22356_1c88e89fb9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l22354_194c986482_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l22356_1c88e89fb9_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l22353_a264cf3bb7_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l22356_1c88e89fb9_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_packages_typert_protocol_src_js_5977e025f8(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_packages_typert_protocol_src_js_35ace10d54(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_35ace10d54"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32 = False
def fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32, unit_232313f05355
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_main_packages_typert_protocol_src_js_66df0ffe32 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_packages_typert_protocol_src_json_value_ts:408")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("isRemoteJsonValue")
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
                        return fn_t2p_main_packages_typert_protocol_src_js_d089b04107(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_d089b04107, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_d089b04107), (state, ))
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

_linked_fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3 = False
def fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3(state, local_t2p_l22357_bb2802fdab_0, local_t2p_l22358_1cdeafe3e4_1, local_t2p_l22359_0d79a67ed9_2, local_t2p_l22360_00367bfc00_3):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3, unit_978244ecfe9e
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3 = True
    with state._heap.frame(state, (local_t2p_l22357_bb2802fdab_0, local_t2p_l22358_1cdeafe3e4_1, local_t2p_l22359_0d79a67ed9_2, local_t2p_l22360_00367bfc00_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l22358_1cdeafe3e4_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l22360_00367bfc00_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l22357_bb2802fdab_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l22360_00367bfc00_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_packages_typert_protocol_src_js_8650a39095(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4 = False
def fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4, unit_232313f05355
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_main_packages_typert_protocol_src_js_8f30f0d1d4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_packages_typert_protocol_src_json_value_ts:861")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("isRemoteUplinkItem")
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
                        return fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_2f96280ba3), (state, ))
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

_linked_fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3 = False
def fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3(state) -> None:
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_main_packages_typert_protocol_src_js_16bf0de3fe(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_16bf0de3fe, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_16bf0de3fe), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_main_packages_typert_protocol_src_js_a5eb9c6e4b(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_a5eb9c6e4b, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_a5eb9c6e4b), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_main_packages_typert_protocol_src_js_4281e04e95(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_4281e04e95, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_4281e04e95), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_main_packages_typert_protocol_src_js_8187a6dc34(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_main_packages_typert_protocol_src_js_8187a6dc34, invoke, clone, state._function_code(fn_t2p_main_packages_typert_protocol_src_js_8187a6dc34), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_packages_typert_protocol_src_js_516cf55765 = False
def fn_t2p_main_packages_typert_protocol_src_js_516cf55765(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_516cf55765"
    global _linked_fn_t2p_main_packages_typert_protocol_src_js_516cf55765, unit_fa6768f26563
    if not _linked_fn_t2p_main_packages_typert_protocol_src_js_516cf55765:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_packages_typert_protocol_src_js_516cf55765 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46340_2d359339de_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46340_2d359339de_1)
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

def fn_t2p_main_packages_typert_protocol_src_js_000ba903ec(state) -> None:
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_000ba903ec"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_packages_typert_protocol_src_js_51cb3db6c3(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_packages_typert_protocol_src_js_d1f8c094cf(state):
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_d1f8c094cf"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_packages_typert_protocol_src_js_516cf55765(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_packages_typert_protocol_src_js_d9899e2310(state) -> None:
    "Generated function: fn_t2p_main_packages_typert_protocol_src_js_d9899e2310"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_packages_typert_protocol_src_js_000ba903ec(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
