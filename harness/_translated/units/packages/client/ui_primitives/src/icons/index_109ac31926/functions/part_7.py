# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__9de9096b01 = False
def fn_packages_client_ui_primitives_src_icons__9de9096b01(state, local_t2p_l16575_f730bae9a9_0, local_t2p_l16576_0378e8374c_1, local_t2p_l16577_8b9f6bf4e7_2, local_t2p_l16578_d1c1108eb5_3, local_t2p_l16579_c7b8d5da35_4):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9de9096b01"
    global _linked_fn_packages_client_ui_primitives_src_icons__9de9096b01, unit_232313f05355, unit_407354bf54fd, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a995d28c97a8, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__9de9096b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_5 as unit_407354bf54fd
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__9de9096b01 = True
    with state._heap.frame(state, (local_t2p_l16575_f730bae9a9_0, local_t2p_l16576_0378e8374c_1, local_t2p_l16577_8b9f6bf4e7_2, local_t2p_l16578_d1c1108eb5_3, local_t2p_l16579_c7b8d5da35_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("defaultSize")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l16580_d0f666b5b2_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _Cell("width")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(False)
                _roots.operands[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l16581_7aaecd14c3_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = _Cell("height")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l16582_946f66a30c_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = _Cell("id")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(False)
                _roots.operands[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l16583_a8901edc20_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("ICON_ARTWORK")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("ICON_ARTWORK")
                _roots.operands[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_23, value_24, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l16578_d1c1108eb5_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_27, value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, value_32)
                _roots.operands[-1].append(value_33)
                local_t2p_l16584_a529f49033_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l16580_d0f666b5b2_8.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l16584_a529f49033_33.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("size")
                _roots.operands[-1].append(value_40)
                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_39, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_36, value_42)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l16584_a529f49033_33.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell("aspect")
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                        _roots.operands[-1].append(value_48)
                        local_t2p_l16585_9608161566_48 = _roots.bind(_Cell(value_48))
                    value_50 = local_t2p_l16585_9608161566_48.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _roots.operands[-1].append(value_52)
                    value_53 = _storage._equal_37f69ecb266d05(value_51, value_52)
                    if value_53:
                        with _roots.heap.scope_context:
                            try:
                                value_55 = 1.0
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_55,))
                                value_57 = _Cell(value_56)
                                value_58 = 1.0
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_58,))
                                value_60 = _Cell(value_59)
                                value_61 = _Vector([value_57, value_60], 2)
                                local_t2p_l16586_df3b9b00da_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l16586_df3b9b00da_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_65)
                        _roots.operands[-1].append(value_66)
                        value_54 = value_66
                    else:
                        value_67 = local_t2p_l16585_9608161566_48.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        _roots.operands[-1].append(value_68)
                        value_54 = value_68
                    value_69 = _roots.keep(value_54)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e(state, value_70)
                _roots.operands[-1].append(value_71)
                local_t2p_l16587_365358048f_71 = _roots.bind(_Cell(value_71))
            with _roots.heap.statement_context:
                value_73 = local_t2p_l16581_7aaecd14c3_12.get()
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l16588_1fe19a5d10_74 = _roots.bind(_Cell(None, False))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_76 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    value_78 = local_t2p_l16587_365358048f_71.get()
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _Cell(0.0)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad(state, value_80, value_81)
                                    _roots.operands[-1].append(value_82)
                                    local_t2p_l16588_1fe19a5d10_74.value = _storage._store_37f69ecb266d05(local_t2p_l16588_1fe19a5d10_74.value, value_82)
                            except _Thrown as value_77:
                                if value_77.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l16589_2474f029da_82 = _roots.bind(_Cell(value_77.value))
                                        with _roots.heap.statement_context:
                                            value_84 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_86():
                                                        with _roots.heap.statement_context:
                                                            value_87 = _roots.keep(None)
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_89 = local_t2p_l16587_365358048f_71.get()
                                                                        _roots.operands[-1].append(value_89)
                                                                        value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                                                        _roots.operands[-1].append(value_90)
                                                                        value_91 = _Cell(value_90)
                                                                        _roots.operands[-1].append(value_91)
                                                                        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_91)
                                                                except _Thrown as value_88:
                                                                    if value_88.type_key == "_exception_37f69ecb266d05":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l16590_b9afc4685e_92 = _roots.bind(_Cell(value_88.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_88:
                                                                value_87 = value_88
                                                            if not isinstance(value_87, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_87):
                                                                        pass
                                                                except BaseException as value_88:
                                                                    value_87 = value_88
                                                            if value_87 is not None:
                                                                raise value_87
                                                    value_86()
                                                except _Thrown as value_85:
                                                    if value_85.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l16591_0a39a3b826_93 = _roots.bind(_Cell(value_85.value))
                                                    else:
                                                        raise
                                            except BaseException as value_85:
                                                value_84 = value_85
                                            if not isinstance(value_84, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_84):
                                                        pass
                                                except BaseException as value_85:
                                                    value_84 = value_85
                                            if value_84 is not None:
                                                raise value_84
                                        with _roots.heap.statement_context:
                                            value_95 = local_t2p_l16589_2474f029da_82.get()
                                            _roots.operands[-1].append(value_95)
                                            value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                            _roots.operands[-1].append(value_96)
                                            raise _Thrown("_exception_37f69ecb266d05", value_96, True)
                                else:
                                    raise
                        except BaseException as value_77:
                            value_76 = value_77
                        if not isinstance(value_76, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_76):
                                    pass
                            except BaseException as value_77:
                                value_76 = value_77
                        if value_76 is not None:
                            raise value_76
                    value_97 = local_t2p_l16588_1fe19a5d10_74.get()
                    _roots.operands[-1].append(value_97)
                    value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                    _roots.operands[-1].append(value_98)
                    value_99 = _roots.keep(value_98)
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_74, value_100)
            with _roots.heap.statement_context:
                value_102 = local_t2p_l16582_946f66a30c_16.get()
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l16592_335f83a980_103 = _roots.bind(_Cell(None, False))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_105 = _roots.keep(None)
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    value_107 = local_t2p_l16587_365358048f_71.get()
                                    _roots.operands[-1].append(value_107)
                                    value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                    _roots.operands[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _roots.operands[-1].append(value_109)
                                    value_110 = _Cell(1.0)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad(state, value_109, value_110)
                                    _roots.operands[-1].append(value_111)
                                    local_t2p_l16592_335f83a980_103.value = _storage._store_37f69ecb266d05(local_t2p_l16592_335f83a980_103.value, value_111)
                            except _Thrown as value_106:
                                if value_106.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l16593_13eafd6eb4_111 = _roots.bind(_Cell(value_106.value))
                                        with _roots.heap.statement_context:
                                            value_113 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_115():
                                                        with _roots.heap.statement_context:
                                                            value_116 = _roots.keep(None)
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_118 = local_t2p_l16587_365358048f_71.get()
                                                                        _roots.operands[-1].append(value_118)
                                                                        value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                                                                        _roots.operands[-1].append(value_119)
                                                                        value_120 = _Cell(value_119)
                                                                        _roots.operands[-1].append(value_120)
                                                                        value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_120)
                                                                except _Thrown as value_117:
                                                                    if value_117.type_key == "_exception_37f69ecb266d05":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l16594_d5614091c6_121 = _roots.bind(_Cell(value_117.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_117:
                                                                value_116 = value_117
                                                            if not isinstance(value_116, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_116):
                                                                        pass
                                                                except BaseException as value_117:
                                                                    value_116 = value_117
                                                            if value_116 is not None:
                                                                raise value_116
                                                    value_115()
                                                except _Thrown as value_114:
                                                    if value_114.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l16595_d4c6ad9db5_122 = _roots.bind(_Cell(value_114.value))
                                                    else:
                                                        raise
                                            except BaseException as value_114:
                                                value_113 = value_114
                                            if not isinstance(value_113, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_113):
                                                        pass
                                                except BaseException as value_114:
                                                    value_113 = value_114
                                            if value_113 is not None:
                                                raise value_113
                                        with _roots.heap.statement_context:
                                            value_124 = local_t2p_l16593_13eafd6eb4_111.get()
                                            _roots.operands[-1].append(value_124)
                                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                            _roots.operands[-1].append(value_125)
                                            raise _Thrown("_exception_37f69ecb266d05", value_125, True)
                                else:
                                    raise
                        except BaseException as value_106:
                            value_105 = value_106
                        if not isinstance(value_105, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_105):
                                    pass
                            except BaseException as value_106:
                                value_105 = value_106
                        if value_105 is not None:
                            raise value_105
                    value_126 = local_t2p_l16592_335f83a980_103.get()
                    _roots.operands[-1].append(value_126)
                    value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                    _roots.operands[-1].append(value_127)
                    value_128 = _roots.keep(value_127)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_103, value_129)
            with _roots.heap.statement_context:
                value_131 = local_t2p_l16587_365358048f_71.get()
                _roots.operands[-1].append(value_131)
                value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                _roots.operands[-1].append(value_132)
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(2.0)
                _roots.operands[-1].append(value_134)
                value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359(state, value_133, value_134)
            with _roots.heap.statement_context:
                value_136 = local_t2p_l16583_a8901edc20_20.get()
                _roots.operands[-1].append(value_136)
                value_137 = _Cell(value_136)
                _roots.operands[-1].append(value_137)
                value_138 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell("iconSymbolId")
                _roots.operands[-1].append(value_140)
                value_141 = _Cell("iconSymbolId")
                _roots.operands[-1].append(value_141)
                value_142 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_139, value_140, value_141)
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                with _roots.heap.scope_context:
                    try:
                        value_146 = local_t2p_l16578_d1c1108eb5_3.get()
                        value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                        value_148 = _Cell(value_147)
                        value_149 = local_t2p_l16579_c7b8d5da35_4.get()
                        value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                        value_151 = _Cell(value_150)
                        value_152 = _Vector([value_148, value_151], 2)
                        local_t2p_l16596_c4863d245b_152 = _roots.bind(_Cell(value_152))
                    finally:
                        _roots.heap.poll()
                    value_154 = _roots.keep(local_t2p_l16596_c4863d245b_152)
                    value_155 = _roots.keep(value_154)
                value_156 = _Cell(value_155)
                _roots.operands[-1].append(value_156)
                value_157 = _Cell("iconSymbolId")
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(True)
                _roots.operands[-1].append(value_158)
                value_159 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_143, value_145, value_156, value_157, value_158)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell(value_159)
                _roots.operands[-1].append(value_160)
                value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_137, value_160)
            with _roots.heap.statement_context:
                value_162 = _Cell("")
                _roots.operands[-1].append(value_162)
                value_163 = _Cell(1.0)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell("")
                _roots.operands[-1].append(value_164)
                value_165 = _Cell(False)
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(True)
                _roots.operands[-1].append(value_166)
                value_167 = local_t2p_l16580_d0f666b5b2_8.get()
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                value_169 = local_t2p_l16581_7aaecd14c3_12.get()
                _roots.operands[-1].append(value_169)
                value_170 = _Cell(value_169)
                _roots.operands[-1].append(value_170)
                value_171 = local_t2p_l16582_946f66a30c_16.get()
                _roots.operands[-1].append(value_171)
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = local_t2p_l16583_a8901edc20_20.get()
                _roots.operands[-1].append(value_173)
                value_174 = _Cell(value_173)
                _roots.operands[-1].append(value_174)
                def value_175(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__20c075007b(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_176 = capture0.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture1.get()
                        value_179 = _Cell(value_178)
                        value_180 = capture2.get()
                        value_181 = _Cell(value_180)
                        value_182 = capture3.get()
                        value_183 = _Cell(value_182)
                        return value_175(value_177, value_179, value_181, value_183)
                    return _Function(unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__20c075007b, invoke, clone, state._function_code(unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__20c075007b), (state, capture0, capture1, capture2, capture3,))
                value_184 = _roots.keep(value_175(value_168, value_170, value_172, value_174))
                value_185 = _Cell(value_184)
                _roots.operands[-1].append(value_185)
                value_186 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_162, value_163, value_164, value_165, value_166, value_185)
                _roots.operands[-1].append(value_186)
                raise _Return(value_186)
            with _roots.heap.statement_context:
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_187)
                raise _Return(value_187)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__b4d7ec916d = False
def fn_packages_client_ui_primitives_src_icons__b4d7ec916d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__b4d7ec916d"
    global _linked_fn_packages_client_ui_primitives_src_icons__b4d7ec916d, unit_054bbff41b18, unit_a995d28c97a8
    if not _linked_fn_packages_client_ui_primitives_src_icons__b4d7ec916d:
        from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        _linked_fn_packages_client_ui_primitives_src_icons__b4d7ec916d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
                value_6 = _Cell(value_5)
                value_7 = _Vector([value_2, value_4, value_6], 3)
                local_t2p_l16801_6f4d321490_7 = _roots.bind(_Cell(value_7))
            finally:
                _roots.heap.poll()
            try:
                value_9 = local_t2p_l16801_6f4d321490_7
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2d28070926 = False
def fn_packages_client_ui_primitives_src_icons__2d28070926(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2d28070926"
    global _linked_fn_packages_client_ui_primitives_src_icons__2d28070926, unit_5f1acd6a945c, unit_d720db95867d
    if not _linked_fn_packages_client_ui_primitives_src_icons__2d28070926:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_8 as unit_d720db95867d
        _linked_fn_packages_client_ui_primitives_src_icons__2d28070926 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("jsx")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__e2afed991a(state)
                    def clone():
                        return value_3()
                    return _Function(unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__e2afed991a, invoke, clone, state._function_code(unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__e2afed991a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("ICON_ARTWORK")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("./artwork.ts")
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_icons__004045837e(state)
                    def clone():
                        return value_10()
                    return _Function(fn_packages_client_ui_primitives_src_icons__004045837e, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_icons__004045837e), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_8, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("iconSymbolId")
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("./artwork.ts")
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_icons__004045837e(state)
                    def clone():
                        return value_17()
                    return _Function(fn_packages_client_ui_primitives_src_icons__004045837e, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_icons__004045837e), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_15, value_16, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _roots.keep(_Vector([value_7, value_14, value_21], 3))
                local_t2p_l16803_8f05bc5a9e_22 = _roots.bind(_Cell(value_22))
            try:
                value_24 = local_t2p_l16803_8f05bc5a9e_22
                _roots.operands[0].append(value_24)
                return value_24
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__004045837e = False
def fn_packages_client_ui_primitives_src_icons__004045837e(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__004045837e"
    global _linked_fn_packages_client_ui_primitives_src_icons__004045837e, unit_a995d28c97a8
    if not _linked_fn_packages_client_ui_primitives_src_icons__004045837e:
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        _linked_fn_packages_client_ui_primitives_src_icons__004045837e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__dd8b538a03 = False
def fn_packages_client_ui_primitives_src_icons__dd8b538a03(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__dd8b538a03"
    global _linked_fn_packages_client_ui_primitives_src_icons__dd8b538a03, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__dd8b538a03:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__dd8b538a03 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__d8e60ffc60.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__6371dcdfd5 = False
def fn_packages_client_ui_primitives_src_icons__6371dcdfd5(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6371dcdfd5"
    global _linked_fn_packages_client_ui_primitives_src_icons__6371dcdfd5, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__6371dcdfd5:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__6371dcdfd5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__16eb787991.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__6153d54b52 = False
def fn_packages_client_ui_primitives_src_icons__6153d54b52(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6153d54b52"
    global _linked_fn_packages_client_ui_primitives_src_icons__6153d54b52, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__6153d54b52:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__6153d54b52 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__1a7dcbb2bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__35f1b40296 = False
def fn_packages_client_ui_primitives_src_icons__35f1b40296(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__35f1b40296"
    global _linked_fn_packages_client_ui_primitives_src_icons__35f1b40296, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__35f1b40296:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__35f1b40296 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__a51639dc22.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__f88ebe27aa = False
def fn_packages_client_ui_primitives_src_icons__f88ebe27aa(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f88ebe27aa"
    global _linked_fn_packages_client_ui_primitives_src_icons__f88ebe27aa, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__f88ebe27aa:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__f88ebe27aa = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__eb73171b23.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__f205ac1298 = False
def fn_packages_client_ui_primitives_src_icons__f205ac1298(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f205ac1298"
    global _linked_fn_packages_client_ui_primitives_src_icons__f205ac1298, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__f205ac1298:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__f205ac1298 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__4ae5917515.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__662da58da8 = False
def fn_packages_client_ui_primitives_src_icons__662da58da8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__662da58da8"
    global _linked_fn_packages_client_ui_primitives_src_icons__662da58da8, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__662da58da8:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__662da58da8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__8ea2b1e837.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__ce1b4a23e4 = False
def fn_packages_client_ui_primitives_src_icons__ce1b4a23e4(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ce1b4a23e4"
    global _linked_fn_packages_client_ui_primitives_src_icons__ce1b4a23e4, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__ce1b4a23e4:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__ce1b4a23e4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__d1137305f0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__c2aca50104 = False
def fn_packages_client_ui_primitives_src_icons__c2aca50104(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c2aca50104"
    global _linked_fn_packages_client_ui_primitives_src_icons__c2aca50104, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__c2aca50104:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__c2aca50104 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__c470b2063b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__fe560ae4cd = False
def fn_packages_client_ui_primitives_src_icons__fe560ae4cd(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fe560ae4cd"
    global _linked_fn_packages_client_ui_primitives_src_icons__fe560ae4cd, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__fe560ae4cd:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__fe560ae4cd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__f8ef4021af.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__86f68f78d6 = False
def fn_packages_client_ui_primitives_src_icons__86f68f78d6(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__86f68f78d6"
    global _linked_fn_packages_client_ui_primitives_src_icons__86f68f78d6, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__86f68f78d6:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__86f68f78d6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__56620cdefb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5 = False
def fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5"
    global _linked_fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__eb9ca2a1d5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconLayersOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__907cbb7123 = False
def fn_packages_client_ui_primitives_src_icons__907cbb7123(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__907cbb7123"
    global _linked_fn_packages_client_ui_primitives_src_icons__907cbb7123, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__907cbb7123:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__907cbb7123 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPanelLeftOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__740f9ac593 = False
def fn_packages_client_ui_primitives_src_icons__740f9ac593(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__740f9ac593"
    global _linked_fn_packages_client_ui_primitives_src_icons__740f9ac593, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__740f9ac593:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__740f9ac593 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPlusOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__48879b30c2 = False
def fn_packages_client_ui_primitives_src_icons__48879b30c2(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__48879b30c2"
    global _linked_fn_packages_client_ui_primitives_src_icons__48879b30c2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__48879b30c2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__48879b30c2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconCheckOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5a8d477f36 = False
def fn_packages_client_ui_primitives_src_icons__5a8d477f36(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5a8d477f36"
    global _linked_fn_packages_client_ui_primitives_src_icons__5a8d477f36, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__5a8d477f36:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__5a8d477f36 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconChevronRightOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__eb4ece5721 = False
def fn_packages_client_ui_primitives_src_icons__eb4ece5721(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__eb4ece5721"
    global _linked_fn_packages_client_ui_primitives_src_icons__eb4ece5721, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__eb4ece5721:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__eb4ece5721 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconEditOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f00a28a571 = False
def fn_packages_client_ui_primitives_src_icons__f00a28a571(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f00a28a571"
    global _linked_fn_packages_client_ui_primitives_src_icons__f00a28a571, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__f00a28a571:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__f00a28a571 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconThinkOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__acd3500b59 = False
def fn_packages_client_ui_primitives_src_icons__acd3500b59(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__acd3500b59"
    global _linked_fn_packages_client_ui_primitives_src_icons__acd3500b59, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__acd3500b59:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__acd3500b59 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPaperclipOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__7c13f4ad10 = False
def fn_packages_client_ui_primitives_src_icons__7c13f4ad10(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7c13f4ad10"
    global _linked_fn_packages_client_ui_primitives_src_icons__7c13f4ad10, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__7c13f4ad10:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__7c13f4ad10 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconLoadingOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__deb5ed870a = False
def fn_packages_client_ui_primitives_src_icons__deb5ed870a(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__deb5ed870a"
    global _linked_fn_packages_client_ui_primitives_src_icons__deb5ed870a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__deb5ed870a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__deb5ed870a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconFolderOpenOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__01239081fa = False
def fn_packages_client_ui_primitives_src_icons__01239081fa(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__01239081fa"
    global _linked_fn_packages_client_ui_primitives_src_icons__01239081fa, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__01239081fa:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__01239081fa = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconLightOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__b771549507 = False
def fn_packages_client_ui_primitives_src_icons__b771549507(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__b771549507"
    global _linked_fn_packages_client_ui_primitives_src_icons__b771549507, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__b771549507:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__b771549507 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDarkOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1c9e6b0229 = False
def fn_packages_client_ui_primitives_src_icons__1c9e6b0229(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1c9e6b0229"
    global _linked_fn_packages_client_ui_primitives_src_icons__1c9e6b0229, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__1c9e6b0229:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__1c9e6b0229 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconInspectOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f9426db4b2 = False
def fn_packages_client_ui_primitives_src_icons__f9426db4b2(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f9426db4b2"
    global _linked_fn_packages_client_ui_primitives_src_icons__f9426db4b2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__f9426db4b2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__f9426db4b2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconUnarchiveOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1f237ec1c7 = False
def fn_packages_client_ui_primitives_src_icons__1f237ec1c7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1f237ec1c7"
    global _linked_fn_packages_client_ui_primitives_src_icons__1f237ec1c7, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__1f237ec1c7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__1f237ec1c7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDragHandleOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2f5202ac3d = False
def fn_packages_client_ui_primitives_src_icons__2f5202ac3d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2f5202ac3d"
    global _linked_fn_packages_client_ui_primitives_src_icons__2f5202ac3d, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__2f5202ac3d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__2f5202ac3d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconSlidersTwoOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__bcb1e11d23 = False
def fn_packages_client_ui_primitives_src_icons__bcb1e11d23(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_icons__bcb1e11d23"
    global _linked_fn_packages_client_ui_primitives_src_icons__bcb1e11d23, unit_f9d988191924
    if not _linked_fn_packages_client_ui_primitives_src_icons__bcb1e11d23:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_1 as unit_f9d988191924
        _linked_fn_packages_client_ui_primitives_src_icons__bcb1e11d23 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__b8e7552c7e(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d5084eebf6 = False
def fn_packages_client_ui_primitives_src_icons__d5084eebf6(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d5084eebf6"
    global _linked_fn_packages_client_ui_primitives_src_icons__d5084eebf6, unit_e40dee95250b
    if not _linked_fn_packages_client_ui_primitives_src_icons__d5084eebf6:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_b as unit_e40dee95250b
        _linked_fn_packages_client_ui_primitives_src_icons__d5084eebf6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__4da208df81(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f4947e52ba = False
def fn_packages_client_ui_primitives_src_icons__f4947e52ba(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f4947e52ba"
    global _linked_fn_packages_client_ui_primitives_src_icons__f4947e52ba, unit_160d15c33710
    if not _linked_fn_packages_client_ui_primitives_src_icons__f4947e52ba:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_3 as unit_160d15c33710
        _linked_fn_packages_client_ui_primitives_src_icons__f4947e52ba = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__b045a514ff(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d73a95d63b = False
def fn_packages_client_ui_primitives_src_icons__d73a95d63b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d73a95d63b"
    global _linked_fn_packages_client_ui_primitives_src_icons__d73a95d63b, unit_428c4b5d13d2
    if not _linked_fn_packages_client_ui_primitives_src_icons__d73a95d63b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_4 as unit_428c4b5d13d2
        _linked_fn_packages_client_ui_primitives_src_icons__d73a95d63b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__aab9f06c6c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8715101e6a = False
def fn_packages_client_ui_primitives_src_icons__8715101e6a(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8715101e6a"
    global _linked_fn_packages_client_ui_primitives_src_icons__8715101e6a, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__8715101e6a:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__8715101e6a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__3136abfc43(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__45647c4614 = False
def fn_packages_client_ui_primitives_src_icons__45647c4614(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__45647c4614"
    global _linked_fn_packages_client_ui_primitives_src_icons__45647c4614, unit_51fbe2345311
    if not _linked_fn_packages_client_ui_primitives_src_icons__45647c4614:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_e as unit_51fbe2345311
        _linked_fn_packages_client_ui_primitives_src_icons__45647c4614 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__264fdbf37b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__917d76cbb1 = False
def fn_packages_client_ui_primitives_src_icons__917d76cbb1(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__917d76cbb1"
    global _linked_fn_packages_client_ui_primitives_src_icons__917d76cbb1, unit_407354bf54fd
    if not _linked_fn_packages_client_ui_primitives_src_icons__917d76cbb1:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_5 as unit_407354bf54fd
        _linked_fn_packages_client_ui_primitives_src_icons__917d76cbb1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__6383c4b051(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__22b0fb4101 = False
def fn_packages_client_ui_primitives_src_icons__22b0fb4101(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__22b0fb4101"
    global _linked_fn_packages_client_ui_primitives_src_icons__22b0fb4101, unit_407354bf54fd
    if not _linked_fn_packages_client_ui_primitives_src_icons__22b0fb4101:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_5 as unit_407354bf54fd
        _linked_fn_packages_client_ui_primitives_src_icons__22b0fb4101 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__c09624cbd4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1a38b82c1c = False
def fn_packages_client_ui_primitives_src_icons__1a38b82c1c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1a38b82c1c"
    global _linked_fn_packages_client_ui_primitives_src_icons__1a38b82c1c, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__1a38b82c1c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__1a38b82c1c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__6aedc705ec(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__44f43707db = False
def fn_packages_client_ui_primitives_src_icons__44f43707db(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__44f43707db"
    global _linked_fn_packages_client_ui_primitives_src_icons__44f43707db, unit_c29b699827ba
    if not _linked_fn_packages_client_ui_primitives_src_icons__44f43707db:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_a as unit_c29b699827ba
        _linked_fn_packages_client_ui_primitives_src_icons__44f43707db = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__8e02733757(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a8c51821ac = False
def fn_packages_client_ui_primitives_src_icons__a8c51821ac(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a8c51821ac"
    global _linked_fn_packages_client_ui_primitives_src_icons__a8c51821ac, unit_c671534e8c34
    if not _linked_fn_packages_client_ui_primitives_src_icons__a8c51821ac:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_2 as unit_c671534e8c34
        _linked_fn_packages_client_ui_primitives_src_icons__a8c51821ac = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__6f5ff2e550(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__78d5ea357f = False
def fn_packages_client_ui_primitives_src_icons__78d5ea357f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__78d5ea357f"
    global _linked_fn_packages_client_ui_primitives_src_icons__78d5ea357f, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__78d5ea357f:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__78d5ea357f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__b3e7ebe665(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0214e4971f = False
def fn_packages_client_ui_primitives_src_icons__0214e4971f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0214e4971f"
    global _linked_fn_packages_client_ui_primitives_src_icons__0214e4971f, unit_e40dee95250b
    if not _linked_fn_packages_client_ui_primitives_src_icons__0214e4971f:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_b as unit_e40dee95250b
        _linked_fn_packages_client_ui_primitives_src_icons__0214e4971f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__fb4d9ea204(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e436145792 = False
def fn_packages_client_ui_primitives_src_icons__e436145792(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e436145792"
    global _linked_fn_packages_client_ui_primitives_src_icons__e436145792, unit_407354bf54fd
    if not _linked_fn_packages_client_ui_primitives_src_icons__e436145792:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_5 as unit_407354bf54fd
        _linked_fn_packages_client_ui_primitives_src_icons__e436145792 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__8281043184(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
