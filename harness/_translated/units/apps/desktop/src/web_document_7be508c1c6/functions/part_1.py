# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4(state, local_t2p_l22010_1e97726924_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4, unit_0e7b2033a4cd, unit_232313f05355, unit_7b3fe7ddb961, unit_82c9f220f41e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_1809f1ddd4 = True
    with state._heap.frame(state, (local_t2p_l22010_1e97726924_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22010_1e97726924_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22010_1e97726924_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("pathname_1049")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = "/"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_8, value_11)
                        value_13 = value_12
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                        _roots.operands[-1].append(value_14)
                        local_t2p_l22011_49ebeab1d8_14 = _roots.bind(_Cell(value_14))
                    value_16 = local_t2p_l22011_49ebeab1d8_14.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l22011_49ebeab1d8_14.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_20 = value_22
                    else:
                        value_23 = local_t2p_l22010_1e97726924_0.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("pathname_1049")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_24, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = "/index.html"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_28,))
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_27, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_32,))
                        _roots.operands[-1].append(value_33)
                        value_20 = value_33
                    value_34 = _roots.keep(value_20)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_35)
                if value_36:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_38 = local_t2p_l22010_1e97726924_0.get()
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell("body_1383")
                                    _roots.operands[-1].append(value_40)
                                    value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_39, value_40)
                                    _roots.operands[-1].append(value_41)
                                    local_t2p_l22012_a7f1da7686_41 = _roots.bind(_Cell(value_41))
                                with _roots.heap.statement_context:
                                    value_43 = local_t2p_l22012_a7f1da7686_41.get()
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = "toString"
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_46,))
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_45, value_48)
                                    _roots.operands[-1].append(value_49)
                                    local_t2p_l22013_f07ef0c622_49 = _roots.bind(_Cell(value_49))
                                with _roots.heap.statement_context:
                                    value_51 = local_t2p_l22012_a7f1da7686_41.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = local_t2p_l22013_f07ef0c622_49.get()
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_53, value_56)
                                    _roots.operands[-1].append(value_57)
                                    local_t2p_l22014_ac521e79cc_57 = _roots.bind(_Cell(value_57))
                                value_59 = local_t2p_l22014_ac521e79cc_57.get()
                                _roots.operands[-1].append(value_59)
                                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l22012_a7f1da7686_41.get()
                                _roots.operands[-1].append(value_62)
                                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = local_t2p_l22013_f07ef0c622_49.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                _roots.operands[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _roots.operands[-1].append(value_67)
                                with _roots.heap.scope_context:
                                    try:
                                        value_68 = _Vector([], 0)
                                        local_t2p_l22015_26127f0e48_68 = _roots.bind(_Cell(value_68))
                                    finally:
                                        _roots.heap.poll()
                                    value_70 = _roots.keep(local_t2p_l22015_26127f0e48_68)
                                    value_71 = _roots.keep(value_70)
                                value_72 = _Cell(value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_61, value_64, value_67, value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = _roots.keep(value_73)
                            local_t2p_l22016_00caaad1ea_74 = _roots.bind(_Cell(value_74))
                        with _roots.heap.statement_context:
                            value_76 = local_t2p_l22016_00caaad1ea_74.get()
                            _roots.operands[-1].append(value_76)
                            value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = "replace"
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_79,))
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_78, value_81)
                            _roots.operands[-1].append(value_82)
                            local_t2p_l22017_67ef2d36d3_82 = _roots.bind(_Cell(value_82))
                        with _roots.heap.statement_context:
                            value_84 = local_t2p_l22016_00caaad1ea_74.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = local_t2p_l22017_67ef2d36d3_82.get()
                            _roots.operands[-1].append(value_87)
                            value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _roots.operands[-1].append(value_89)
                            value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_86, value_89)
                            _roots.operands[-1].append(value_90)
                            local_t2p_l22018_ee156ac174_90 = _roots.bind(_Cell(value_90))
                        value_92 = local_t2p_l22018_ee156ac174_90.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = local_t2p_l22016_00caaad1ea_74.get()
                        _roots.operands[-1].append(value_95)
                        value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = local_t2p_l22017_67ef2d36d3_82.get()
                        _roots.operands[-1].append(value_98)
                        value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_101 = "<head>"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_101,))
                                _roots.operands[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _roots.operands[-1].append(value_103)
                                value_104 = "<head>"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_104,))
                                _roots.operands[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _roots.operands[-1].append(value_106)
                                value_107 = state.global_t2p_main_apps_desktop_src_web_document_t_88947fd7c7.get()
                                _roots.operands[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell("BOOT")
                                _roots.operands[-1].append(value_109)
                                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_108, value_109)
                                _roots.operands[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _roots.operands[-1].append(value_111)
                                value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsAdd_263966____425502e858(state, value_106, value_111)
                                _roots.operands[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                value_114 = _roots.keep(_Vector([value_103, value_113], 2))
                                local_t2p_l22019_96181d47d4_114 = _roots.bind(_Cell(value_114))
                            value_116 = _roots.keep(local_t2p_l22019_96181d47d4_114)
                            value_117 = _roots.keep(value_116)
                        value_118 = _Cell(value_117)
                        _roots.operands[-1].append(value_118)
                        value_119 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_94, value_97, value_100, value_118)
                        _roots.operands[-1].append(value_119)
                        value_120 = _roots.keep(value_119)
                    value_37 = value_120
                else:
                    value_121 = _Cell("Uint8Array")
                    _roots.operands[-1].append(value_121)
                    value_122 = _Cell(True)
                    _roots.operands[-1].append(value_122)
                    value_123 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_121, value_122)
                    _roots.operands[-1].append(value_123)
                    value_124 = _Cell(value_123)
                    _roots.operands[-1].append(value_124)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_125 = local_t2p_l22010_1e97726924_0.get()
                            _roots.operands[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = _Cell("body_1383")
                            _roots.operands[-1].append(value_127)
                            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_126, value_127)
                            _roots.operands[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _roots.operands[-1].append(value_129)
                            value_130 = _roots.keep(_Vector([value_129], 1))
                            local_t2p_l22020_08ed7afe3f_130 = _roots.bind(_Cell(value_130))
                        value_132 = _roots.keep(local_t2p_l22020_08ed7afe3f_130)
                        value_133 = _roots.keep(value_132)
                    value_134 = _Cell(value_133)
                    _roots.operands[-1].append(value_134)
                    value_135 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_124, value_134)
                    _roots.operands[-1].append(value_135)
                    value_37 = value_135
                value_136 = _Cell(value_37)
                _roots.operands[-1].append(value_136)
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_136)
            with _roots.heap.statement_context:
                value_138 = local_t2p_l22010_1e97726924_0.get()
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                def value_140():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43(state, _Cell(argument0))
                    def clone():
                        return value_140()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_5bd84b3f43), (state, ))
                value_141 = _roots.keep(value_140())
                value_142 = _Cell(value_141)
                _roots.operands[-1].append(value_142)
                value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_139, value_142)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2 = False
def fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2(state, local_t2p_l22030_ca36e0146d_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2, unit_a28d0c353178, unit_c9f498e38315
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_c22a5874d2 = True
    with state._heap.frame(state, (local_t2p_l22030_ca36e0146d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22030_ca36e0146d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_6c61b48af9), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8 = False
def fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8(state, local_t2p_l22045_03bcd5ce16_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8, unit_5168c8e763fe, unit_652154849734, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_9b6bb1ffb8 = True
    with state._heap.frame(state, (local_t2p_l22045_03bcd5ce16_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22045_03bcd5ce16_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_5)
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l22045_03bcd5ce16_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4c4ac102c8(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4c4ac102c8, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4c4ac102c8), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22045_03bcd5ce16_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_3f2605044f), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_25561f2249 = False
def fn_t2p_main_apps_desktop_src_web_document_t_25561f2249(state, local_t2p_l22083_6c7e86d943_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_25561f2249"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_25561f2249, unit_3752c4612e87, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_25561f2249:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_25561f2249 = True
    with state._heap.frame(state, (local_t2p_l22083_6c7e86d943_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("url_1016")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("url")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("pathname_1049")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("pathname")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_9, value_10, value_11, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("target_1181")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("target")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(False)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_15, value_16, value_17, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("directory_1265")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("directory")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(False)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_21, value_22, value_23, value_24)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("body_1383")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("body")
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(True)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_27, value_28, value_29, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("content_1583")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("content")
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(False)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_33, value_34, value_35, value_36)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l22083_6c7e86d943_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69(state, _Cell(argument0))
                    def clone():
                        return value_40()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69), (state, ))
                value_41 = _roots.keep(value_40())
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_39, value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a = False
def fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a(state, local_t2p_l22087_6e00420e82_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a = True
    with state._heap.frame(state, (local_t2p_l22087_6e00420e82_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22087_6e00420e82_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22087_6e00420e82_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:863:879:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22087_6e00420e82_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_eb4c181a6a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_baae4f49a2 = False
def fn_t2p_main_apps_desktop_src_web_document_t_baae4f49a2(state, local_t2p_l22090_773895f3ec_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_baae4f49a2"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_baae4f49a2, unit_232313f05355, unit_7b3fe7ddb961, unit_89c14bc7799f, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_baae4f49a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_baae4f49a2 = True
    with state._heap.frame(state, (local_t2p_l22090_773895f3ec_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22090_773895f3ec_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22090_773895f3ec_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("end_2424")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = 0.0
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("Lt")
                _roots.operands[-1].append(value_12)
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, value_8, value_11, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_14,))
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_16)
                if value_17:
                    value_19 = local_t2p_l22090_773895f3ec_0.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell("cookie_2236")
                    _roots.operands[-1].append(value_21)
                    value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_20, value_21)
                    _roots.operands[-1].append(value_22)
                    value_18 = value_22
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l22090_773895f3ec_0.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("cookie_2236")
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_24, value_25)
                            _roots.operands[-1].append(value_26)
                            local_t2p_l22091_f1d2db3223_26 = _roots.bind(_Cell(value_26))
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l22091_f1d2db3223_26.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = "slice"
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_30, value_33)
                            _roots.operands[-1].append(value_34)
                            local_t2p_l22092_9f29cf2caa_34 = _roots.bind(_Cell(value_34))
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l22091_f1d2db3223_26.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = local_t2p_l22092_9f29cf2caa_34.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_38, value_41)
                            _roots.operands[-1].append(value_42)
                            local_t2p_l22093_00b97a3e99_42 = _roots.bind(_Cell(value_42))
                        value_44 = local_t2p_l22093_00b97a3e99_42.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l22091_f1d2db3223_26.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l22092_9f29cf2caa_34.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_53 = 0.0
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_53,))
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = local_t2p_l22090_773895f3ec_0.get()
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = _Cell("end_2424")
                                _roots.operands[-1].append(value_58)
                                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_57, value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _roots.operands[-1].append(value_60)
                                value_61 = _roots.keep(_Vector([value_55, value_60], 2))
                                local_t2p_l22094_c32a55ae77_61 = _roots.bind(_Cell(value_61))
                            value_63 = _roots.keep(local_t2p_l22094_c32a55ae77_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_46, value_49, value_52, value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _roots.keep(value_66)
                    value_18 = value_67
                value_68 = _Cell(value_18)
                _roots.operands[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_68)
            with _roots.heap.statement_context:
                value_70 = local_t2p_l22090_773895f3ec_0.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                def value_72():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_111398ed92(state, _Cell(argument0))
                    def clone():
                        return value_72()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_111398ed92, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_111398ed92), (state, ))
                value_73 = _roots.keep(value_72())
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_71, value_74)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd = False
def fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd(state, local_t2p_l22128_d3f563edc3_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_6bf1fce6bd = True
    with state._heap.frame(state, (local_t2p_l22128_d3f563edc3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22128_d3f563edc3_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2 = False
def fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2(state, local_t2p_l22129_b96a34502f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_72e6e99ff2 = True
    with state._heap.frame(state, (local_t2p_l22129_b96a34502f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22129_b96a34502f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22129_b96a34502f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39 = False
def fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39(state, local_t2p_l22147_fe8beced32_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39, unit_89c14bc7799f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_74e7e40f39 = True
    with state._heap.frame(state, (local_t2p_l22147_fe8beced32_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22147_fe8beced32_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_3296")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("name")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22147_fe8beced32_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf = False
def fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf(state, local_t2p_l22188_4bc0390282_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2502c9d3bf = True
    with state._heap.frame(state, (local_t2p_l22188_4bc0390282_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22188_4bc0390282_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_5440")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("name")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22188_4bc0390282_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_8a830738a8), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4, unit_0016c83a1c07, unit_8bbb157562b1
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_7a0c0c03e4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_web_document_ts:846")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("serveWebDocument")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(2.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd(state, value_1, value_2, value_3, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf = False
def fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf, unit_8bbb157562b1, unit_c20380890349
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_a3c1bf94cf = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_web_document_ts:3164")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("removeLegacyHostCookies")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(2.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_0317856897(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_0317856897, invoke, clone, state._function_code(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_0317856897), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd(state, value_1, value_2, value_3, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd = False
def fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd, unit_5782a712917a, unit_5f1acd6a945c, unit_652154849734, unit_82c9f220f41e, unit_cde0abf33f19, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_9693164dfd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_ae5dc6d037(state)
                    def clone():
                        return value_3()
                    return _Function(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_ae5dc6d037, invoke, clone, state._function_code(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_ae5dc6d037), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd(state)
                    def clone():
                        return value_6()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_b49d672cbd), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3(state)
                    def clone():
                        return value_12()
                    return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_c729bb56f3), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_bd42f07d08(state)
                    def clone():
                        return value_15()
                    return _Function(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_bd42f07d08, invoke, clone, state._function_code(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_bd42f07d08), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46339_4ca11fed63_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46339_4ca11fed63_1)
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
