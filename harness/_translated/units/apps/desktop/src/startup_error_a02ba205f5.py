# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f = False
def fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f(state, local_t2p_l21214_4737746719_0, local_t2p_l21215_d552e3125b_1, local_t2p_l21216_d556adbcde_2, local_t2p_l21217_3ed1d05d62_3):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f = True
    with state._heap.frame(state, (local_t2p_l21214_4737746719_0, local_t2p_l21215_d552e3125b_1, local_t2p_l21216_d556adbcde_2, local_t2p_l21217_3ed1d05d62_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("message")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l21218_e30d97610a_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21218_e30d97610a_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21217_3ed1d05d62_3.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("AggregateError")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_13, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_19,))
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_21)
                if value_22:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_24 = _Vector([], 0)
                                    local_t2p_l21219_424fb4b57d_24 = _roots.bind(_Cell(value_24))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_26 = local_t2p_l21219_424fb4b57d_24.get()
                                    _roots.operands[-1].append(value_26)
                                    value_27 = local_t2p_l21217_3ed1d05d62_3.get()
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _roots.operands[-1].append(value_29)
                                    value_30 = _Cell("message")
                                    _roots.operands[-1].append(value_30)
                                    value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_29, value_30)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _roots.keep(value_26.capacity)
                                    try:
                                        value_26.cells.append(_Cell(value_31))
                                        value_33 = _roots.keep(len(value_26.cells))
                                        value_26.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                        if value_26.capacity != value_32:
                                            value_26.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                with _roots.heap.statement_context:
                                    value_34 = _roots.keep(local_t2p_l21219_424fb4b57d_24)
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_36 = local_t2p_l21217_3ed1d05d62_3.get()
                                            _roots.operands[-1].append(value_36)
                                            value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                            _roots.operands[-1].append(value_37)
                                            value_38 = _Cell(value_37)
                                            _roots.operands[-1].append(value_38)
                                            value_39 = _Cell("errors")
                                            _roots.operands[-1].append(value_39)
                                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                                            _roots.operands[-1].append(value_40)
                                            local_t2p_l21220_98bdb1e201_40 = _roots.bind(_Cell(value_40))
                                        with _roots.heap.statement_context:
                                            value_42 = local_t2p_l21220_98bdb1e201_40.get()
                                            _roots.operands[-1].append(value_42)
                                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                            _roots.operands[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _roots.operands[-1].append(value_44)
                                            value_45 = "map"
                                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_45,))
                                            _roots.operands[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _roots.operands[-1].append(value_47)
                                            value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_44, value_47)
                                            _roots.operands[-1].append(value_48)
                                            local_t2p_l21221_01e5aade03_48 = _roots.bind(_Cell(value_48))
                                        with _roots.heap.statement_context:
                                            value_50 = local_t2p_l21220_98bdb1e201_40.get()
                                            _roots.operands[-1].append(value_50)
                                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                            _roots.operands[-1].append(value_51)
                                            value_52 = _Cell(value_51)
                                            _roots.operands[-1].append(value_52)
                                            value_53 = local_t2p_l21221_01e5aade03_48.get()
                                            _roots.operands[-1].append(value_53)
                                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                            _roots.operands[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _roots.operands[-1].append(value_55)
                                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_52, value_55)
                                            _roots.operands[-1].append(value_56)
                                            local_t2p_l21222_fec47b9c47_56 = _roots.bind(_Cell(value_56))
                                        value_58 = local_t2p_l21222_fec47b9c47_56.get()
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = local_t2p_l21220_98bdb1e201_40.get()
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _roots.operands[-1].append(value_63)
                                        value_64 = local_t2p_l21221_01e5aade03_48.get()
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _roots.operands[-1].append(value_66)
                                        def value_67():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_68 = _Cell("")
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = _Cell(1.0)
                                                    _roots.operands[-1].append(value_69)
                                                    value_70 = _Cell("item => desktopErrorState(item).message")
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = _Cell(False)
                                                    _roots.operands[-1].append(value_71)
                                                    value_72 = _Cell(True)
                                                    _roots.operands[-1].append(value_72)
                                                    def value_73():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn_t2p_main_apps_desktop_src_startup_error__1af52765e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_73()
                                                        return _Function(fn_t2p_main_apps_desktop_src_startup_error__1af52765e4, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__1af52765e4), (state, ))
                                                    value_74 = _roots.keep(value_73())
                                                    value_75 = _Cell(value_74)
                                                    _roots.operands[-1].append(value_75)
                                                    value_76 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_68, value_69, value_70, value_71, value_72, value_75)
                                                    _roots.operands[-1].append(value_76)
                                                    value_77 = _Cell(value_76)
                                                    _roots.operands[-1].append(value_77)
                                                    value_78 = _roots.keep(_Vector([value_77], 1))
                                                    local_t2p_l21223_48e0910ccb_78 = _roots.bind(_Cell(value_78))
                                                value_80 = _roots.keep(local_t2p_l21223_48e0910ccb_78)
                                                value_81 = _roots.keep(value_80)
                                            return value_81
                                        value_82 = _roots.keep(value_67())
                                        value_83 = _Cell(value_82)
                                        _roots.operands[-1].append(value_83)
                                        value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_60, value_63, value_66, value_83)
                                        _roots.operands[-1].append(value_84)
                                        value_85 = _roots.keep(value_84)
                                    value_86 = _Cell(value_85)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_201818____4cf61ad7ee(state, value_35, value_86)
                                value_88 = _roots.keep(local_t2p_l21219_424fb4b57d_24)
                                value_89 = _roots.keep(value_88)
                            value_90 = _Cell(value_89)
                            _roots.operands[-1].append(value_90)
                            value_91 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_90)
                            _roots.operands[-1].append(value_91)
                            local_t2p_l21224_65f10f0c6a_91 = _roots.bind(_Cell(value_91))
                        with _roots.heap.statement_context:
                            value_93 = local_t2p_l21224_65f10f0c6a_91.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _roots.operands[-1].append(value_95)
                            value_96 = "join"
                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_96,))
                            _roots.operands[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_95, value_98)
                            _roots.operands[-1].append(value_99)
                            local_t2p_l21225_4b35c3c612_99 = _roots.bind(_Cell(value_99))
                        with _roots.heap.statement_context:
                            value_101 = local_t2p_l21224_65f10f0c6a_91.get()
                            _roots.operands[-1].append(value_101)
                            value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                            _roots.operands[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = local_t2p_l21225_4b35c3c612_99.get()
                            _roots.operands[-1].append(value_104)
                            value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_103, value_106)
                            _roots.operands[-1].append(value_107)
                            local_t2p_l21226_82eb181987_107 = _roots.bind(_Cell(value_107))
                        value_109 = local_t2p_l21226_82eb181987_107.get()
                        _roots.operands[-1].append(value_109)
                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                        _roots.operands[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _roots.operands[-1].append(value_111)
                        value_112 = local_t2p_l21224_65f10f0c6a_91.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = local_t2p_l21225_4b35c3c612_99.get()
                        _roots.operands[-1].append(value_115)
                        value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                        _roots.operands[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _roots.operands[-1].append(value_117)
                        with _roots.heap.scope_context:
                            try:
                                value_118 = "\n"
                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_118,))
                                value_120 = _Cell(value_119)
                                value_121 = _Vector([value_120], 1)
                                local_t2p_l21227_031c2a1a54_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l21227_031c2a1a54_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        value_126 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_111, value_114, value_117, value_125)
                        _roots.operands[-1].append(value_126)
                        value_127 = _roots.keep(value_126)
                    value_23 = value_127
                else:
                    value_128 = local_t2p_l21217_3ed1d05d62_3.get()
                    _roots.operands[-1].append(value_128)
                    value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                    _roots.operands[-1].append(value_129)
                    value_130 = _Cell(value_129)
                    _roots.operands[-1].append(value_130)
                    value_131 = _Cell("Error")
                    _roots.operands[-1].append(value_131)
                    value_132 = _Cell(True)
                    _roots.operands[-1].append(value_132)
                    value_133 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_131, value_132)
                    _roots.operands[-1].append(value_133)
                    value_134 = _Cell(value_133)
                    _roots.operands[-1].append(value_134)
                    value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstanceOf_80655____f08139ec0b(state, value_130, value_134)
                    value_136 = value_135
                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_136,))
                    _roots.operands[-1].append(value_137)
                    value_138 = _Cell(value_137)
                    _roots.operands[-1].append(value_138)
                    value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_138)
                    if value_139:
                        value_141 = local_t2p_l21217_3ed1d05d62_3.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                        _roots.operands[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell("message")
                        _roots.operands[-1].append(value_144)
                        value_145 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_143, value_144)
                        _roots.operands[-1].append(value_145)
                        value_140 = value_145
                    else:
                        value_146 = _Cell("String")
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(True)
                        _roots.operands[-1].append(value_147)
                        value_148 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_146, value_147)
                        _roots.operands[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _roots.operands[-1].append(value_149)
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _roots.operands[-1].append(value_151)
                        with _roots.heap.scope_context:
                            try:
                                value_152 = local_t2p_l21217_3ed1d05d62_3.get()
                                value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                value_154 = _Cell(value_153)
                                value_155 = _Vector([value_154], 1)
                                local_t2p_l21228_f7162df745_155 = _roots.bind(_Cell(value_155))
                            finally:
                                _roots.heap.poll()
                            value_157 = _roots.keep(local_t2p_l21228_f7162df745_155)
                            value_158 = _roots.keep(value_157)
                        value_159 = _Cell(value_158)
                        _roots.operands[-1].append(value_159)
                        value_160 = _Cell("String")
                        _roots.operands[-1].append(value_160)
                        value_161 = _Cell(True)
                        _roots.operands[-1].append(value_161)
                        value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_149, value_151, value_159, value_160, value_161)
                        _roots.operands[-1].append(value_162)
                        value_140 = value_162
                    value_23 = value_140
                value_163 = _Cell(value_23)
                _roots.operands[-1].append(value_163)
                value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_10, value_163)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_165 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_165)
                        local_t2p_l21229_4c38e5c05b_165 = _roots.bind(_Cell(value_165))
                    with _roots.heap.statement_context:
                        value_167 = local_t2p_l21229_4c38e5c05b_165.get()
                        _roots.operands[-1].append(value_167)
                        value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                        _roots.operands[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = _Cell("phase")
                        _roots.operands[-1].append(value_170)
                        value_171 = "error"
                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_171,))
                        _roots.operands[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _roots.operands[-1].append(value_173)
                        value_174 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_169, value_170, value_173)
                    with _roots.heap.statement_context:
                        value_175 = local_t2p_l21229_4c38e5c05b_165.get()
                        _roots.operands[-1].append(value_175)
                        value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                        _roots.operands[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _roots.operands[-1].append(value_177)
                        value_178 = _Cell("message")
                        _roots.operands[-1].append(value_178)
                        value_179 = local_t2p_l21218_e30d97610a_7.get()
                        _roots.operands[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_180)
                        _roots.operands[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _roots.operands[-1].append(value_182)
                        value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_177, value_178, value_182)
                    value_184 = local_t2p_l21229_4c38e5c05b_165.get()
                    _roots.operands[-1].append(value_184)
                    value_185 = _storage._copy_37f69ecb266d05(value_184, False)
                    _roots.operands[-1].append(value_185)
                    value_186 = _roots.keep(value_185)
                _roots.operands[0].append(value_186)
                return value_186
            try:
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_187)
                return value_187
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_startup_error__7961fe65f5(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__7961fe65f5"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_startup_error__bfec7d061a(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__bfec7d061a"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21230_979b827ece_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21230_979b827ece_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_startup_error__40faf91427 = False
def fn_t2p_main_apps_desktop_src_startup_error__40faf91427(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__40faf91427"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__40faf91427, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__40faf91427:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_startup_error__40faf91427 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5 = False
def fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5, unit_5f1acd6a945c
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("desktopErrorState")
                _roots.operands[-1].append(value_1)
                value_2 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("desktopErrorState_226")
                _roots.operands[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_098c8211d8(state, value_1, value_3, value_4, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l21231_392f66fc07_10 = _roots.bind(_Cell(value_10))
            try:
                value_12 = local_t2p_l21231_392f66fc07_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_startup_error__10e4dfdcc0(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__10e4dfdcc0"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l21232_476353d2f3_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l21232_476353d2f3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35 = False
def fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35(state, local_t2p_l21233_2073f2c89f_0, local_t2p_l21234_51b9e0dcb0_1, local_t2p_l21235_b335bc538e_2, local_t2p_l21236_39421c4d72_3):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35 = True
    with state._heap.frame(state, (local_t2p_l21233_2073f2c89f_0, local_t2p_l21234_51b9e0dcb0_1, local_t2p_l21235_b335bc538e_2, local_t2p_l21236_39421c4d72_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21234_51b9e0dcb0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21236_39421c4d72_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21233_2073f2c89f_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21236_39421c4d72_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_apps_desktop_src_startup_error__1f6071c72f(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673 = False
def fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673(state, local_t2p_l21237_7771dfad91_0, local_t2p_l21238_0c0dc13e56_1, local_t2p_l21239_7be7f7b539_2, local_t2p_l21240_8277919c11_3):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673 = True
    with state._heap.frame(state, (local_t2p_l21237_7771dfad91_0, local_t2p_l21238_0c0dc13e56_1, local_t2p_l21239_7be7f7b539_2, local_t2p_l21240_8277919c11_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p_main_apps_desktop_src_startup_error_ts:226")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("desktopErrorState")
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
                        return fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35), (state, ))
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
                        value_18 = local_t2p_l21240_8277919c11_3.get()
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_20], 1)
                        local_t2p_l21241_51fc8ff034_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l21241_51fc8ff034_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("desktopErrorState")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(True)
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_17, value_25, value_26, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("message")
                _roots.operands[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_29, value_30)
                _roots.operands[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_startup_error__1af52765e4 = False
def fn_t2p_main_apps_desktop_src_startup_error__1af52765e4(state, local_t2p_l21242_0e5823c01a_0, local_t2p_l21243_1ad058f522_1, local_t2p_l21244_dd1460c16b_2, local_t2p_l21245_f14a3a6610_3):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__1af52765e4"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__1af52765e4, unit_978244ecfe9e
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__1af52765e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_main_apps_desktop_src_startup_error__1af52765e4 = True
    with state._heap.frame(state, (local_t2p_l21242_0e5823c01a_0, local_t2p_l21243_1ad058f522_1, local_t2p_l21244_dd1460c16b_2, local_t2p_l21245_f14a3a6610_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l21245_f14a3a6610_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l21242_0e5823c01a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l21243_1ad058f522_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21245_f14a3a6610_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_main_apps_desktop_src_startup_error__9f8faf6673(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_startup_error__18ca37a00a(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__18ca37a00a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a = False
def fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a, unit_232313f05355
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_main_apps_desktop_src_startup_error__59bb08ba1a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_startup_error_ts:226")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("desktopErrorState")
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
                        return fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__ce3b06ae35), (state, ))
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

_linked_fn_t2p_main_apps_desktop_src_startup_error__e85c981182 = False
def fn_t2p_main_apps_desktop_src_startup_error__e85c981182(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__e85c981182"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__e85c981182, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__e85c981182:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_startup_error__e85c981182 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_startup_error__bfec7d061a(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__bfec7d061a, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__bfec7d061a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_startup_error__7961fe65f5(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__7961fe65f5, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__7961fe65f5), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__b82ba032a5), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_startup_error__10e4dfdcc0(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_main_apps_desktop_src_startup_error__10e4dfdcc0, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_startup_error__10e4dfdcc0), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd = False
def fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd"
    global _linked_fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46334_9f62c36452_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46334_9f62c36452_1)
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

def fn_t2p_main_apps_desktop_src_startup_error__feef11da4e(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__feef11da4e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_startup_error__e85c981182(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_startup_error__da22c3e0e8(state):
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__da22c3e0e8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_startup_error__3c493ce7fd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_main_apps_desktop_src_startup_error__1fdcb2826d(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_startup_error__1fdcb2826d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_main_apps_desktop_src_startup_error__feef11da4e(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
