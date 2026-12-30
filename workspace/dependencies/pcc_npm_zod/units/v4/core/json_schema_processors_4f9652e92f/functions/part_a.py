# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414"
    if not _by_value:
        local_t2p_l417_d86c330bbb_0 = local_t2p_l417_d86c330bbb_0._value if not local_t2p_l417_d86c330bbb_0._state else local_t2p_l417_d86c330bbb_0.get()
        local_t2p_l418_86f5d81ddc_1 = local_t2p_l418_86f5d81ddc_1._value if not local_t2p_l418_86f5d81ddc_1._state else local_t2p_l418_86f5d81ddc_1.get()
        local_t2p_l420_2323411c5e_3 = local_t2p_l420_2323411c5e_3._value if not local_t2p_l420_2323411c5e_3._state else local_t2p_l420_2323411c5e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414, unit_2e1e15b8e991, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414 = True
    try:
        value_5 = local_t2p_l420_2323411c5e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l417_d86c330bbb_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l418_86f5d81ddc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l420_2323411c5e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l420_2323411c5e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3, local_t2p_l513_e75f8ec5d5_4, local_t2p_l514_a1b60fd3d9_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04"
    if not _by_value:
        local_t2p_l509_30ff9f5cf5_0 = local_t2p_l509_30ff9f5cf5_0._value if not local_t2p_l509_30ff9f5cf5_0._state else local_t2p_l509_30ff9f5cf5_0.get()
        local_t2p_l513_e75f8ec5d5_4 = local_t2p_l513_e75f8ec5d5_4._value if not local_t2p_l513_e75f8ec5d5_4._state else local_t2p_l513_e75f8ec5d5_4.get()
        local_t2p_l514_a1b60fd3d9_5 = local_t2p_l514_a1b60fd3d9_5._value if not local_t2p_l514_a1b60fd3d9_5._state else local_t2p_l514_a1b60fd3d9_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04, unit_0ff292b212bb, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_308d9c1f04 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minimum", False, True)
        local_t2p_l515_5a7553e71f_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maximum", False, True)
        local_t2p_l516_ae30b01bc5_9 = value_9
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_fa2a2f4bda
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "setFormat", True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l513_e75f8ec5d5_4
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l514_a1b60fd3d9_5
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "format", True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_15, value_18], 2)
        local_t2p_l517_0d317d136f_19 = _Cell(value_19)
        value_21 = local_t2p_l517_0d317d136f_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_22, "setFormat", True, True)
        value_24 = local_t2p_l509_30ff9f5cf5_0
        value_25 = local_t2p_l514_a1b60fd3d9_5
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "format", True)
        value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_24, value_26, True)
        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_27, True)
        local_t2p_l518_0660c091ee_28 = value_28
        value_30 = local_t2p_l515_5a7553e71f_7
        local_t2p_l519_8cffd8b1b1_30 = _Cell(None, False)
        value_32 = None
        try:
            try:
                value_34 = local_t2p_l518_0660c091ee_28
                value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_34, 0.0, True)
                local_t2p_l519_8cffd8b1b1_30._value = value_35
                local_t2p_l519_8cffd8b1b1_30._state = 0
            except _Thrown as value_33:
                if value_33.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l520_24a0ed1c81_35 = _Cell(value_33.value)
                    value_37 = None
                    try:
                        try:
                            def value_39():
                                nonlocal local_t2p_l509_30ff9f5cf5_0, local_t2p_l513_e75f8ec5d5_4, local_t2p_l514_a1b60fd3d9_5
                                value_40 = None
                                try:
                                    try:
                                        value_42 = local_t2p_l518_0660c091ee_28
                                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_42, True)
                                    except _Thrown as value_41:
                                        if value_41.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l521_fb7dbd9e24_43 = _Cell(value_41.value)
                                        else:
                                            raise
                                except BaseException as value_41:
                                    value_40 = value_41
                                if not isinstance(value_40, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_40):
                                            pass
                                    except BaseException as value_41:
                                        value_40 = value_41
                                if value_40 is not None:
                                    raise value_40
                            value_39()
                        except _Thrown as value_38:
                            if value_38.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l522_60f1e343f3_44 = _Cell(value_38.value)
                            else:
                                raise
                    except BaseException as value_38:
                        value_37 = value_38
                    if not isinstance(value_37, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_37):
                                pass
                        except BaseException as value_38:
                            value_37 = value_38
                    if value_37 is not None:
                        raise value_37
                    value_46 = local_t2p_l520_24a0ed1c81_35._value if not local_t2p_l520_24a0ed1c81_35._state else local_t2p_l520_24a0ed1c81_35.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_46, True)
                else:
                    raise
        except BaseException as value_33:
            value_32 = value_33
        if not isinstance(value_32, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_32):
                    pass
            except BaseException as value_33:
                value_32 = value_33
        if value_32 is not None:
            raise value_32
        value_47 = local_t2p_l519_8cffd8b1b1_30._value if not local_t2p_l519_8cffd8b1b1_30._state else local_t2p_l519_8cffd8b1b1_30.get()
        value_48 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_48, True)
        value_50 = local_t2p_l516_ae30b01bc5_9
        local_t2p_l523_dc52ff6926_50 = _Cell(None, False)
        value_52 = None
        try:
            try:
                value_54 = local_t2p_l518_0660c091ee_28
                value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_54, 1.0, True)
                local_t2p_l523_dc52ff6926_50._value = value_55
                local_t2p_l523_dc52ff6926_50._state = 0
            except _Thrown as value_53:
                if value_53.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l524_fe15ee999e_55 = _Cell(value_53.value)
                    value_57 = None
                    try:
                        try:
                            def value_59():
                                nonlocal local_t2p_l509_30ff9f5cf5_0, local_t2p_l513_e75f8ec5d5_4, local_t2p_l514_a1b60fd3d9_5
                                value_60 = None
                                try:
                                    try:
                                        value_62 = local_t2p_l518_0660c091ee_28
                                        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_62, True)
                                    except _Thrown as value_61:
                                        if value_61.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l525_a3d70e171d_63 = _Cell(value_61.value)
                                        else:
                                            raise
                                except BaseException as value_61:
                                    value_60 = value_61
                                if not isinstance(value_60, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_60):
                                            pass
                                    except BaseException as value_61:
                                        value_60 = value_61
                                if value_60 is not None:
                                    raise value_60
                            value_59()
                        except _Thrown as value_58:
                            if value_58.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l526_573d1a5220_64 = _Cell(value_58.value)
                            else:
                                raise
                    except BaseException as value_58:
                        value_57 = value_58
                    if not isinstance(value_57, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_57):
                                pass
                        except BaseException as value_58:
                            value_57 = value_58
                    if value_57 is not None:
                        raise value_57
                    value_66 = local_t2p_l524_fe15ee999e_55._value if not local_t2p_l524_fe15ee999e_55._state else local_t2p_l524_fe15ee999e_55.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_66, True)
                else:
                    raise
        except BaseException as value_53:
            value_52 = value_53
        if not isinstance(value_52, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_52):
                    pass
            except BaseException as value_53:
                value_52 = value_53
        if value_52 is not None:
            raise value_52
        value_67 = local_t2p_l523_dc52ff6926_50._value if not local_t2p_l523_dc52ff6926_50._state else local_t2p_l523_dc52ff6926_50.get()
        value_68 = value_67
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_68, True)
        value_70 = local_t2p_l518_0660c091ee_28
        value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_70, 2.0, True)
        value_72 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d
        value_72 = value_72._value if not value_72._state else value_72.get()
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "narrowMin", True)
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_75 = local_t2p_l513_e75f8ec5d5_4
        value_76 = _Cell(value_75)
        value_77 = "minimum"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l515_5a7553e71f_7
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
        value_82 = _Cell(value_81)
        value_83 = _Vector([value_76, value_79, value_82], 3)
        local_t2p_l527_e0c5459c24_83 = _Cell(value_83)
        value_85 = local_t2p_l527_e0c5459c24_83
        value_86 = value_85
        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_73, value_74, value_86, "narrowMin", True, True)
        value_88 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17
        value_88 = value_88._value if not value_88._state else value_88.get()
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_88, "narrowMax", True)
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_91 = local_t2p_l513_e75f8ec5d5_4
        value_92 = _Cell(value_91)
        value_93 = "maximum"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l516_ae30b01bc5_9
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = _Cell(value_97)
        value_99 = _Vector([value_92, value_95, value_98], 3)
        local_t2p_l528_c499f3437c_99 = _Cell(value_99)
        value_101 = local_t2p_l528_c499f3437c_99
        value_102 = value_101
        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_89, value_90, value_102, "narrowMax", True, True)
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_104)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd(state, local_t2p_l712_bf83713cf2_0, local_t2p_l713_5ca124dbfe_1, local_t2p_l714_8cfc59fefb_2, local_t2p_l715_cfe8407563_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd"
    if not _by_value:
        local_t2p_l712_bf83713cf2_0 = local_t2p_l712_bf83713cf2_0._value if not local_t2p_l712_bf83713cf2_0._state else local_t2p_l712_bf83713cf2_0.get()
        local_t2p_l713_5ca124dbfe_1 = local_t2p_l713_5ca124dbfe_1._value if not local_t2p_l713_5ca124dbfe_1._state else local_t2p_l713_5ca124dbfe_1.get()
        local_t2p_l715_cfe8407563_3 = local_t2p_l715_cfe8407563_3._value if not local_t2p_l715_cfe8407563_3._state else local_t2p_l715_cfe8407563_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd, unit_51fda80c043a, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd = True
    try:
        value_5 = local_t2p_l715_cfe8407563_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l712_bf83713cf2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l713_5ca124dbfe_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l715_cfe8407563_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416(state, local_t2p_l878_8a378dbd45_0, local_t2p_l879_00509f165a_1, local_t2p_l880_52670afae0_2, local_t2p_l881_b4a7eb71be_3, local_t2p_l882_9d551eadc5_4, local_t2p_l883_04753322ef_5, local_t2p_l884_c044311f5f_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416"
    if not _by_value:
        local_t2p_l881_b4a7eb71be_3 = local_t2p_l881_b4a7eb71be_3._value if not local_t2p_l881_b4a7eb71be_3._state else local_t2p_l881_b4a7eb71be_3.get()
        local_t2p_l882_9d551eadc5_4 = local_t2p_l882_9d551eadc5_4._value if not local_t2p_l882_9d551eadc5_4._state else local_t2p_l882_9d551eadc5_4.get()
        local_t2p_l883_04753322ef_5 = local_t2p_l883_04753322ef_5._value if not local_t2p_l883_04753322ef_5._state else local_t2p_l883_04753322ef_5.get()
        local_t2p_l884_c044311f5f_6 = local_t2p_l884_c044311f5f_6._value if not local_t2p_l884_c044311f5f_6._state else local_t2p_l884_c044311f5f_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d00ce0416 = True
    try:
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "handleUnrepresentable", "handleUnrepresentable", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l881_b4a7eb71be_3
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l882_9d551eadc5_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l883_04753322ef_5
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l884_c044311f5f_6
        value_18 = _Cell(value_17)
        value_19 = "Undefined cannot be represented in JSON Schema"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_12, value_14, value_16, value_18, value_21], 5)
        local_t2p_l885_4a798794b6_22 = _Cell(value_22)
        value_24 = local_t2p_l885_4a798794b6_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_25, "handleUnrepresentable", True, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058(state, local_t2p_l902_a41dcfb6d4_0, local_t2p_l903_d57d2019b6_1, local_t2p_l904_e7b9d7ae21_2, local_t2p_l905_9650a0a178_3, local_t2p_l906_90092b2cc7_4, local_t2p_l907_a3437a993c_5, local_t2p_l908_7db36b2428_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058"
    if not _by_value:
        local_t2p_l907_a3437a993c_5 = local_t2p_l907_a3437a993c_5._value if not local_t2p_l907_a3437a993c_5._state else local_t2p_l907_a3437a993c_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058, unit_232313f05355, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058 = True
    try:
        value_8 = local_t2p_l907_a3437a993c_5
        local_t2p_l909_909fbe256a_8 = value_8
        value_10 = "not"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        local_t2p_l910_a5cac83124_11 = value_11
        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l911_219720eed0_13 = value_13
        value_15 = local_t2p_l911_219720eed0_13
        value_16 = value_15
        local_t2p_l912_0f23a44815_16 = value_16
        value_18 = local_t2p_l909_909fbe256a_8
        value_19 = local_t2p_l910_a5cac83124_11
        value_20 = local_t2p_l912_0f23a44815_16
        value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_18, value_19, value_20, True, True)
        value_22 = local_t2p_l912_0f23a44815_16
        value_23 = value_22
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75(state, local_t2p_l928_9ea648a8e3_0, local_t2p_l929_04d031ed53_1, local_t2p_l930_8fc8a77fd2_2, local_t2p_l931_ee078de018_3, local_t2p_l932_91bedf4b7a_4, local_t2p_l933_33669da8e1_5, local_t2p_l934_aad8be63d6_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bea3c4ea75 = True
    _leaf_result = None
    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_8
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e = False
def fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e"
    if not _by_value:
        local_t2p_l1005_b9cccd6e93_3 = local_t2p_l1005_b9cccd6e93_3._value if not local_t2p_l1005_b9cccd6e93_3._state else local_t2p_l1005_b9cccd6e93_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e = True
    try:
        value_5 = local_t2p_l1005_b9cccd6e93_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "number"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3(state, local_t2p_l1010_9d06159309_0, local_t2p_l1011_0b8148a55f_1, local_t2p_l1012_d9641f60b9_2, local_t2p_l1013_78f7c393d1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3"
    if not _by_value:
        local_t2p_l1013_78f7c393d1_3 = local_t2p_l1013_78f7c393d1_3._value if not local_t2p_l1013_78f7c393d1_3._state else local_t2p_l1013_78f7c393d1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1762ab33c3 = True
    try:
        value_5 = local_t2p_l1013_78f7c393d1_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "string"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c = False
def fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c(state, local_t2p_l1034_89709077ed_0, local_t2p_l1035_96afe2a29e_1, local_t2p_l1036_fc230e2556_2, local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c"
    if not _by_value:
        local_t2p_l1037_810c09e7d3_3 = local_t2p_l1037_810c09e7d3_3._value if not local_t2p_l1037_810c09e7d3_3._state else local_t2p_l1037_810c09e7d3_3.get()
        local_t2p_l1038_e517f62b16_4 = local_t2p_l1038_e517f62b16_4._value if not local_t2p_l1038_e517f62b16_4._state else local_t2p_l1038_e517f62b16_4.get()
        local_t2p_l1039_1785849b0e_5 = local_t2p_l1039_1785849b0e_5._value if not local_t2p_l1039_1785849b0e_5._state else local_t2p_l1039_1785849b0e_5.get()
        local_t2p_l1040_4a3a623d6b_6 = local_t2p_l1040_4a3a623d6b_6._value if not local_t2p_l1040_4a3a623d6b_6._state else local_t2p_l1040_4a3a623d6b_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8372636341b8, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d20b8c3527a4, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1041_ac7d1b4b58_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "vals", False, True)
        local_t2p_l1042_a61ab5391d_10 = value_10
        value_12 = local_t2p_l1041_ac7d1b4b58_8
        value_13 = local_t2p_l1037_810c09e7d3_3
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "_zod", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "def", True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_17 = local_t2p_l1041_ac7d1b4b58_8
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "values", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "length", True)
        value_21 = 0.0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = local_t2p_l1039_1785849b0e_5
            local_t2p_l1043_5ebca06a31_27 = value_27
            value_29 = "not"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            local_t2p_l1044_8a09be45bd_30 = value_30
            value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1045_ab2d5a769b_32 = value_32
            value_34 = local_t2p_l1045_ab2d5a769b_32
            value_35 = value_34
            local_t2p_l1046_8a5979f102_35 = value_35
            value_37 = local_t2p_l1043_5ebca06a31_27
            value_38 = local_t2p_l1044_8a09be45bd_30
            value_39 = local_t2p_l1046_8a5979f102_35
            value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_37, value_38, value_39, True, True)
            value_41 = local_t2p_l1046_8a5979f102_35
            value_42 = value_41
            value_43 = value_42
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_44)
        else:
            pass
        value_45 = local_t2p_l1042_a61ab5391d_10
        value_46 = _Vector([], 0)
        local_t2p_l1047_ebda1aa032_46 = _Cell(value_46)
        value_48 = local_t2p_l1047_ebda1aa032_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_49, True)
        value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_50, True)
        value_52 = local_t2p_l1041_ac7d1b4b58_8
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "values", True)
        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_54, True)
        local_t2p_l1048_766e164b27_55 = value_55
        value_57 = local_t2p_l1048_766e164b27_55
        value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_57, 0.0, True)
        local_t2p_l1049_1a0bc7ea77_58 = value_58
        value_60 = None
        try:
            try:
                while True:
                    value_62 = local_t2p_l1049_1a0bc7ea77_58
                    value_63 = value_62 >= 0.0
                    value_64 = value_63
                    if not value_64:
                        break
                    try:
                        def value_65():
                            nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6, local_t2p_l1049_1a0bc7ea77_58
                            value_66 = local_t2p_l1048_766e164b27_55
                            value_67 = local_t2p_l1049_1a0bc7ea77_58
                            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_66, value_67, True)
                            local_t2p_l1050_c6e972a369_68 = value_68
                            value_70 = local_t2p_l1050_c6e972a369_68
                            value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                            value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_70, value_71, True)
                            value_73 = value_72
                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
                            if value_75:
                                value_76 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
                                value_76 = value_76._value if not value_76._state else value_76.get()
                                value_77 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_76, "handleUnrepresentable", "handleUnrepresentable", True)
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_79 = local_t2p_l1037_810c09e7d3_3
                                value_80 = _Cell(value_79)
                                value_81 = local_t2p_l1038_e517f62b16_4
                                value_82 = _Cell(value_81)
                                value_83 = local_t2p_l1039_1785849b0e_5
                                value_84 = _Cell(value_83)
                                value_85 = local_t2p_l1040_4a3a623d6b_6
                                value_86 = _Cell(value_85)
                                value_87 = "Literal `undefined` cannot be represented in JSON Schema"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                value_89 = _Cell(value_88)
                                value_90 = _Vector([value_80, value_82, value_84, value_86, value_89], 5)
                                local_t2p_l1051_c275c7fbfe_90 = _Cell(value_90)
                                value_92 = local_t2p_l1051_c275c7fbfe_90
                                value_93 = value_92
                                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_77, value_78, value_93, "handleUnrepresentable", True, True)
                                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94, True)
                                if value_95:
                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    raise _Return(value_96)
                                else:
                                    pass
                            else:
                                value_97 = local_t2p_l1050_c6e972a369_68
                                value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_97, True)
                                value_99 = value_98
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                                value_101 = "bigint"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_100, value_102, True)
                                value_104 = value_103
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_104,))
                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
                                if value_106:
                                    value_107 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
                                    value_107 = value_107._value if not value_107._state else value_107.get()
                                    value_108 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_107, "handleUnrepresentable", "handleUnrepresentable", True)
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_110 = local_t2p_l1037_810c09e7d3_3
                                    value_111 = _Cell(value_110)
                                    value_112 = local_t2p_l1038_e517f62b16_4
                                    value_113 = _Cell(value_112)
                                    value_114 = local_t2p_l1039_1785849b0e_5
                                    value_115 = _Cell(value_114)
                                    value_116 = local_t2p_l1040_4a3a623d6b_6
                                    value_117 = _Cell(value_116)
                                    value_118 = "BigInt literals cannot be represented in JSON Schema"
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                    value_120 = _Cell(value_119)
                                    value_121 = _Vector([value_111, value_113, value_115, value_117, value_120], 5)
                                    local_t2p_l1052_78b45c0cec_121 = _Cell(value_121)
                                    value_123 = local_t2p_l1052_78b45c0cec_121
                                    value_124 = value_123
                                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_108, value_109, value_124, "handleUnrepresentable", True, True)
                                    value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_125, True)
                                    if value_126:
                                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        raise _Return(value_127)
                                    else:
                                        pass
                                    value_128 = local_t2p_l1042_a61ab5391d_10
                                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128, True)
                                    local_t2p_l1053_2918442e62_129 = value_129
                                    value_131 = local_t2p_l1053_2918442e62_129
                                    value_132 = "push"
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                    value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_131, value_133, True)
                                    local_t2p_l1054_6d22659b4b_134 = value_134
                                    value_136 = local_t2p_l1053_2918442e62_129
                                    value_137 = local_t2p_l1054_6d22659b4b_134
                                    value_138 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_136, value_137, True)
                                    local_t2p_l1055_c754651b30_138 = value_138
                                    value_140 = local_t2p_l1055_c754651b30_138
                                    value_141 = local_t2p_l1053_2918442e62_129
                                    value_142 = local_t2p_l1054_6d22659b4b_134
                                    value_143 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                                    value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_145 = local_t2p_l1050_c6e972a369_68
                                    value_146 = _Cell(value_145)
                                    value_147 = _Vector([value_146], 1)
                                    local_t2p_l1056_07a6cac437_147 = _Cell(value_147)
                                    value_149 = local_t2p_l1056_07a6cac437_147
                                    value_150 = value_149
                                    value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_143, value_144, value_150, "Number", True, True)
                                    value_152 = _Cell(value_151)
                                    value_153 = _Vector([value_152], 1)
                                    local_t2p_l1057_38a370793d_153 = _Cell(value_153)
                                    value_155 = local_t2p_l1057_38a370793d_153
                                    value_156 = value_155
                                    value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_140, value_141, value_142, value_156, True)
                                    value_158 = value_157
                                else:
                                    value_159 = local_t2p_l1042_a61ab5391d_10
                                    value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
                                    local_t2p_l1058_45c2ad1b1e_160 = value_160
                                    value_162 = local_t2p_l1058_45c2ad1b1e_160
                                    value_163 = "push"
                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                    value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_162, value_164, True)
                                    local_t2p_l1059_28710943fe_165 = value_165
                                    value_167 = local_t2p_l1058_45c2ad1b1e_160
                                    value_168 = local_t2p_l1059_28710943fe_165
                                    value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_167, value_168, True)
                                    local_t2p_l1060_b52a25be5c_169 = value_169
                                    value_171 = local_t2p_l1060_b52a25be5c_169
                                    value_172 = local_t2p_l1058_45c2ad1b1e_160
                                    value_173 = local_t2p_l1059_28710943fe_165
                                    value_174 = local_t2p_l1050_c6e972a369_68
                                    value_175 = _Cell(value_174)
                                    value_176 = _Vector([value_175], 1)
                                    local_t2p_l1061_5e89641294_176 = _Cell(value_176)
                                    value_178 = local_t2p_l1061_5e89641294_176
                                    value_179 = value_178
                                    value_180 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_171, value_172, value_173, value_179, True)
                                    value_181 = value_180
                        value_65()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_182():
                            nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6, local_t2p_l1049_1a0bc7ea77_58
                            value_183 = local_t2p_l1048_766e164b27_55
                            value_184 = local_t2p_l1049_1a0bc7ea77_58
                            value_185 = value_184 + 1.0
                            value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_183, value_185, True)
                            local_t2p_l1049_1a0bc7ea77_58 = value_186
                        value_182()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_61:
                if value_61.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1062_6b4fc901c6_186 = _Cell(value_61.value)
                    value_188 = None
                    try:
                        try:
                            def value_190():
                                nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6, local_t2p_l1049_1a0bc7ea77_58
                                value_191 = local_t2p_l1048_766e164b27_55
                                value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_191, True)
                            value_190()
                        except _Thrown as value_189:
                            if value_189.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1063_0832bcb60b_192 = _Cell(value_189.value)
                            else:
                                raise
                    except BaseException as value_189:
                        value_188 = value_189
                    if not isinstance(value_188, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_188):
                                pass
                        except BaseException as value_189:
                            value_188 = value_189
                    if value_188 is not None:
                        raise value_188
                    value_194 = local_t2p_l1062_6b4fc901c6_186._value if not local_t2p_l1062_6b4fc901c6_186._state else local_t2p_l1062_6b4fc901c6_186.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_194, True)
                else:
                    raise
        except BaseException as value_61:
            value_60 = value_61
        if not isinstance(value_60, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_60):
                    value_195 = local_t2p_l1048_766e164b27_55
                    value_196 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_195, True)
            except BaseException as value_61:
                value_60 = value_61
        if value_60 is not None:
            raise value_60
        value_197 = local_t2p_l1042_a61ab5391d_10
        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
        value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, "length", True)
        value_200 = 0.0
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_200,))
        value_202 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_199, value_201, True)
        value_203 = value_202
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
        value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_204, True)
        if value_205:
            pass
        else:
            value_206 = local_t2p_l1042_a61ab5391d_10
            value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206, True)
            value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_207, "length", True)
            value_209 = 1.0
            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_209,))
            value_211 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_208, value_210, True)
            value_212 = value_211
            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_212,))
            value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_213, True)
            if value_214:
                value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "val", False, True)
                local_t2p_l1064_86bb99a3f7_215 = value_215
                value_217 = local_t2p_l1064_86bb99a3f7_215
                value_218 = local_t2p_l1042_a61ab5391d_10
                value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218, True)
                value_220 = 0.0
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_220,))
                value_222 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_219, value_221, True)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_217, value_222, True)
                value_224 = local_t2p_l1039_1785849b0e_5
                local_t2p_l1065_b6437e2bdf_224 = value_224
                value_226 = "type"
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                local_t2p_l1066_a9cef2f0ee_227 = value_227
                def value_229():
                    nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                    value_230 = local_t2p_l1064_86bb99a3f7_215
                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
                    value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_233 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_231, value_232, True)
                    value_234 = value_233
                    value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_234,))
                    value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_235, True)
                    if value_236:
                        value_238 = "null"
                        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                        value_237 = value_239
                    else:
                        value_240 = local_t2p_l1064_86bb99a3f7_215
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240, True)
                        value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_241, True)
                        value_243 = value_242
                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                        value_237 = value_244
                    local_t2p_l1067_c3e4b71e2a_244 = value_237
                    value_246 = local_t2p_l1065_b6437e2bdf_224
                    value_247 = local_t2p_l1066_a9cef2f0ee_227
                    value_248 = local_t2p_l1067_c3e4b71e2a_244
                    value_249 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_246, value_247, value_248, True, True)
                    value_250 = local_t2p_l1067_c3e4b71e2a_244
                    value_251 = value_250
                    return value_251
                value_252 = value_229()
                value_253 = value_252
                value_254 = local_t2p_l1038_e517f62b16_4
                value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "target", True)
                value_256 = "draft-04"
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                value_258 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_255, value_257, True)
                value_259 = value_258
                value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_259,))
                local_t2p_l1068_9c6f4a6a20_260 = value_260
                value_262 = local_t2p_l1068_9c6f4a6a20_260
                value_263 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_262, True)
                if value_263:
                    value_265 = local_t2p_l1068_9c6f4a6a20_260
                    value_264 = value_265
                else:
                    value_266 = local_t2p_l1038_e517f62b16_4
                    value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_266, "target", True)
                    value_268 = "openapi-3.0"
                    value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                    value_270 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_267, value_269, True)
                    value_271 = value_270
                    value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
                    value_264 = value_272
                value_273 = value_264
                value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_273, True)
                if value_274:
                    def value_275():
                        nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                        value_276 = local_t2p_l1039_1785849b0e_5
                        local_t2p_l1069_35e641afb9_276 = value_276
                        value_278 = "enum"
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                        local_t2p_l1070_222e61ecf2_279 = value_279
                        value_281 = local_t2p_l1064_86bb99a3f7_215
                        value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281, True)
                        value_283 = _Cell(value_282)
                        value_284 = _Vector([value_283], 1)
                        local_t2p_l1071_f0f9021633_284 = _Cell(value_284)
                        value_286 = local_t2p_l1071_f0f9021633_284
                        value_287 = value_286
                        value_288 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_287, True)
                        local_t2p_l1072_381d99d455_288 = value_288
                        value_290 = local_t2p_l1069_35e641afb9_276
                        value_291 = local_t2p_l1070_222e61ecf2_279
                        value_292 = local_t2p_l1072_381d99d455_288
                        value_293 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_290, value_291, value_292, True, True)
                        value_294 = local_t2p_l1072_381d99d455_288
                        value_295 = value_294
                        value_296 = value_295
                    value_275()
                else:
                    def value_297():
                        nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                        value_298 = local_t2p_l1039_1785849b0e_5
                        local_t2p_l1073_d3f4cd62d8_298 = value_298
                        value_300 = "const"
                        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                        local_t2p_l1074_a84142884e_301 = value_301
                        value_303 = local_t2p_l1064_86bb99a3f7_215
                        value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303, True)
                        local_t2p_l1075_ffeb29e619_304 = value_304
                        value_306 = local_t2p_l1073_d3f4cd62d8_298
                        value_307 = local_t2p_l1074_a84142884e_301
                        value_308 = local_t2p_l1075_ffeb29e619_304
                        value_309 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_306, value_307, value_308, True, True)
                        value_310 = local_t2p_l1075_ffeb29e619_304
                        value_311 = value_310
                        value_312 = value_311
                    value_297()
            else:
                value_313 = local_t2p_l1042_a61ab5391d_10
                value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313, True)
                local_t2p_l1076_f52cbb6b74_314 = value_314
                value_316 = local_t2p_l1076_f52cbb6b74_314
                value_317 = "every"
                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_317,))
                value_319 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_316, value_318, True)
                local_t2p_l1077_62f6da52b6_319 = value_319
                value_321 = local_t2p_l1076_f52cbb6b74_314
                value_322 = local_t2p_l1077_62f6da52b6_319
                value_323 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_321, value_322, True)
                local_t2p_l1078_67d9741ce8_323 = value_323
                value_325 = local_t2p_l1078_67d9741ce8_323
                value_326 = local_t2p_l1076_f52cbb6b74_314
                value_327 = local_t2p_l1077_62f6da52b6_319
                def value_328():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_328()
                    return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b), (state, ))
                value_329 = value_328()
                value_330 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(v) => typeof v === \"number\"", False, True, value_329, True)
                value_331 = _Cell(value_330)
                value_332 = _Vector([value_331], 1)
                local_t2p_l1079_9cc8432b89_332 = _Cell(value_332)
                value_334 = local_t2p_l1079_9cc8432b89_332
                value_335 = value_334
                value_336 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_325, value_326, value_327, value_335, True)
                value_337 = value_336
                value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_337, True)
                if value_338:
                    def value_339():
                        nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                        value_340 = local_t2p_l1039_1785849b0e_5
                        local_t2p_l1080_1e6d6bb388_340 = value_340
                        value_342 = "type"
                        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
                        local_t2p_l1081_3a73078b19_343 = value_343
                        value_345 = "number"
                        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                        local_t2p_l1082_f5e6d694dc_346 = value_346
                        value_348 = local_t2p_l1080_1e6d6bb388_340
                        value_349 = local_t2p_l1081_3a73078b19_343
                        value_350 = local_t2p_l1082_f5e6d694dc_346
                        value_351 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_348, value_349, value_350, True, True)
                        value_352 = local_t2p_l1082_f5e6d694dc_346
                        value_353 = value_352
                        value_354 = value_353
                        return value_354
                    value_355 = value_339()
                else:
                    pass
                value_356 = local_t2p_l1042_a61ab5391d_10
                value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356, True)
                local_t2p_l1083_5432959034_357 = value_357
                value_359 = local_t2p_l1083_5432959034_357
                value_360 = "every"
                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                value_362 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_359, value_361, True)
                local_t2p_l1084_e30b5e190e_362 = value_362
                value_364 = local_t2p_l1083_5432959034_357
                value_365 = local_t2p_l1084_e30b5e190e_362
                value_366 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_364, value_365, True)
                local_t2p_l1085_1218bcd9c5_366 = value_366
                value_368 = local_t2p_l1085_1218bcd9c5_366
                value_369 = local_t2p_l1083_5432959034_357
                value_370 = local_t2p_l1084_e30b5e190e_362
                def value_371():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_371()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_b03a87871d), (state, ))
                value_372 = value_371()
                value_373 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(v) => typeof v === \"string\"", False, True, value_372, True)
                value_374 = _Cell(value_373)
                value_375 = _Vector([value_374], 1)
                local_t2p_l1086_57a3be4a1d_375 = _Cell(value_375)
                value_377 = local_t2p_l1086_57a3be4a1d_375
                value_378 = value_377
                value_379 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_368, value_369, value_370, value_378, True)
                value_380 = value_379
                value_381 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_380, True)
                if value_381:
                    def value_382():
                        nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                        value_383 = local_t2p_l1039_1785849b0e_5
                        local_t2p_l1087_3316335c97_383 = value_383
                        value_385 = "type"
                        value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                        local_t2p_l1088_6ec90a5108_386 = value_386
                        value_388 = "string"
                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                        local_t2p_l1089_a8052eb324_389 = value_389
                        value_391 = local_t2p_l1087_3316335c97_383
                        value_392 = local_t2p_l1088_6ec90a5108_386
                        value_393 = local_t2p_l1089_a8052eb324_389
                        value_394 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_391, value_392, value_393, True, True)
                        value_395 = local_t2p_l1089_a8052eb324_389
                        value_396 = value_395
                        value_397 = value_396
                        return value_397
                    value_398 = value_382()
                else:
                    pass
                value_399 = local_t2p_l1042_a61ab5391d_10
                value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399, True)
                local_t2p_l1090_04032e6ced_400 = value_400
                value_402 = local_t2p_l1090_04032e6ced_400
                value_403 = "every"
                value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                value_405 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_402, value_404, True)
                local_t2p_l1091_b2f5ec971b_405 = value_405
                value_407 = local_t2p_l1090_04032e6ced_400
                value_408 = local_t2p_l1091_b2f5ec971b_405
                value_409 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_407, value_408, True)
                local_t2p_l1092_b1d9b8ff39_409 = value_409
                value_411 = local_t2p_l1092_b1d9b8ff39_409
                value_412 = local_t2p_l1090_04032e6ced_400
                value_413 = local_t2p_l1091_b2f5ec971b_405
                def value_414():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_414()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_7b714a849d), (state, ))
                value_415 = value_414()
                value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(v) => typeof v === \"boolean\"", False, True, value_415, True)
                value_417 = _Cell(value_416)
                value_418 = _Vector([value_417], 1)
                local_t2p_l1093_c475a4fb51_418 = _Cell(value_418)
                value_420 = local_t2p_l1093_c475a4fb51_418
                value_421 = value_420
                value_422 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_411, value_412, value_413, value_421, True)
                value_423 = value_422
                value_424 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_423, True)
                if value_424:
                    def value_425():
                        nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                        value_426 = local_t2p_l1039_1785849b0e_5
                        local_t2p_l1094_94c0690383_426 = value_426
                        value_428 = "type"
                        value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
                        local_t2p_l1095_baf5403672_429 = value_429
                        value_431 = "boolean"
                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                        local_t2p_l1096_5d05e007d6_432 = value_432
                        value_434 = local_t2p_l1094_94c0690383_426
                        value_435 = local_t2p_l1095_baf5403672_429
                        value_436 = local_t2p_l1096_5d05e007d6_432
                        value_437 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_434, value_435, value_436, True, True)
                        value_438 = local_t2p_l1096_5d05e007d6_432
                        value_439 = value_438
                        value_440 = value_439
                        return value_440
                    value_441 = value_425()
                else:
                    pass
                value_442 = local_t2p_l1042_a61ab5391d_10
                value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442, True)
                local_t2p_l1097_e0f447ecb2_443 = value_443
                value_445 = local_t2p_l1097_e0f447ecb2_443
                value_446 = "every"
                value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                value_448 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_445, value_447, True)
                local_t2p_l1098_5d247c8d0c_448 = value_448
                value_450 = local_t2p_l1097_e0f447ecb2_443
                value_451 = local_t2p_l1098_5d247c8d0c_448
                value_452 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_450, value_451, True)
                local_t2p_l1099_8ad209721c_452 = value_452
                value_454 = local_t2p_l1099_8ad209721c_452
                value_455 = local_t2p_l1097_e0f447ecb2_443
                value_456 = local_t2p_l1098_5d247c8d0c_448
                def value_457():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_457()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_d976ea06e2), (state, ))
                value_458 = value_457()
                value_459 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(v) => v === null", False, True, value_458, True)
                value_460 = _Cell(value_459)
                value_461 = _Vector([value_460], 1)
                local_t2p_l1100_f951e1fb31_461 = _Cell(value_461)
                value_463 = local_t2p_l1100_f951e1fb31_461
                value_464 = value_463
                value_465 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_454, value_455, value_456, value_464, True)
                value_466 = value_465
                value_467 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_466, True)
                if value_467:
                    def value_468():
                        nonlocal local_t2p_l1037_810c09e7d3_3, local_t2p_l1038_e517f62b16_4, local_t2p_l1039_1785849b0e_5, local_t2p_l1040_4a3a623d6b_6
                        value_469 = local_t2p_l1039_1785849b0e_5
                        local_t2p_l1101_34f40f1705_469 = value_469
                        value_471 = "type"
                        value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_471,))
                        local_t2p_l1102_f3c56e2d52_472 = value_472
                        value_474 = "null"
                        value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
                        local_t2p_l1103_a74c1398dc_475 = value_475
                        value_477 = local_t2p_l1101_34f40f1705_469
                        value_478 = local_t2p_l1102_f3c56e2d52_472
                        value_479 = local_t2p_l1103_a74c1398dc_475
                        value_480 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_477, value_478, value_479, True, True)
                        value_481 = local_t2p_l1103_a74c1398dc_475
                        value_482 = value_481
                        value_483 = value_482
                        return value_483
                    value_484 = value_468()
                else:
                    pass
                value_485 = local_t2p_l1039_1785849b0e_5
                local_t2p_l1104_b2e9ccb814_485 = value_485
                value_487 = "enum"
                value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                local_t2p_l1105_9b84fb5548_488 = value_488
                value_490 = local_t2p_l1042_a61ab5391d_10
                value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490, True)
                local_t2p_l1106_9c8d00aa3c_491 = value_491
                value_493 = local_t2p_l1104_b2e9ccb814_485
                value_494 = local_t2p_l1105_9b84fb5548_488
                value_495 = local_t2p_l1106_9c8d00aa3c_491
                value_496 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_493, value_494, value_495, True, True)
                value_497 = local_t2p_l1106_9c8d00aa3c_491
                value_498 = value_497
                value_499 = value_498
        value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_500)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_589258efa2(state, local_t2p_l1107_9cec19b6df_0, local_t2p_l1108_afe448de57_1, local_t2p_l1109_d7d3661532_2, local_t2p_l1110_fb1984120f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_589258efa2"
    if not _by_value:
        local_t2p_l1107_9cec19b6df_0 = local_t2p_l1107_9cec19b6df_0._value if not local_t2p_l1107_9cec19b6df_0._state else local_t2p_l1107_9cec19b6df_0.get()
        local_t2p_l1108_afe448de57_1 = local_t2p_l1108_afe448de57_1._value if not local_t2p_l1108_afe448de57_1._state else local_t2p_l1108_afe448de57_1.get()
        local_t2p_l1110_fb1984120f_3 = local_t2p_l1110_fb1984120f_3._value if not local_t2p_l1110_fb1984120f_3._state else local_t2p_l1110_fb1984120f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_589258efa2 = True
    try:
        value_5 = local_t2p_l1110_fb1984120f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1107_9cec19b6df_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1108_afe448de57_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1110_fb1984120f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1110_fb1984120f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1110_fb1984120f_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1110_fb1984120f_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = fn____npm_cache_packages_e149b34141797f1bdf_3bcc5b828c(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6(state, local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1, local_t2p_l1375_ec670c2adc_2, local_t2p_l1376_1843ceeb01_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6"
    if not _by_value:
        local_t2p_l1373_3dd7f02064_0 = local_t2p_l1373_3dd7f02064_0._value if not local_t2p_l1373_3dd7f02064_0._state else local_t2p_l1373_3dd7f02064_0.get()
        local_t2p_l1374_66dc219c2c_1 = local_t2p_l1374_66dc219c2c_1._value if not local_t2p_l1374_66dc219c2c_1._state else local_t2p_l1374_66dc219c2c_1.get()
        local_t2p_l1376_1843ceeb01_3 = local_t2p_l1376_1843ceeb01_3._value if not local_t2p_l1376_1843ceeb01_3._state else local_t2p_l1376_1843ceeb01_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6, unit_51fda80c043a, unit_c1e6fe15c088
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6 = True
    try:
        value_5 = local_t2p_l1376_1843ceeb01_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1373_3dd7f02064_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1374_66dc219c2c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1376_1843ceeb01_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1376_1843ceeb01_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1376_1843ceeb01_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l1376_1843ceeb01_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1(state, local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, local_t2p_l1421_7a7f85c6ff_2, local_t2p_l1422_0c1ef68a4a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1"
    if not _by_value:
        local_t2p_l1422_0c1ef68a4a_3 = local_t2p_l1422_0c1ef68a4a_3._value if not local_t2p_l1422_0c1ef68a4a_3._state else local_t2p_l1422_0c1ef68a4a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f711d95f1 = True
    try:
        value_5 = local_t2p_l1422_0c1ef68a4a_3
        value_6 = "allOf"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_5, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        local_t2p_l1423_b61c97da51_10 = value_10
        value_12 = local_t2p_l1423_b61c97da51_10
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l1424_668479c746_15 = value_15
            value_17 = local_t2p_l1424_668479c746_15
            value_18 = "keys"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
            local_t2p_l1425_1dcc05f7da_20 = value_20
            value_22 = local_t2p_l1424_668479c746_15
            value_23 = local_t2p_l1425_1dcc05f7da_20
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
            local_t2p_l1426_ff7fc8d328_24 = value_24
            value_26 = local_t2p_l1426_ff7fc8d328_24
            value_27 = local_t2p_l1424_668479c746_15
            value_28 = local_t2p_l1425_1dcc05f7da_20
            value_29 = local_t2p_l1422_0c1ef68a4a_3
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l1427_6d872f23b1_31 = _Cell(value_31)
            value_33 = local_t2p_l1427_6d872f23b1_31
            value_34 = value_33
            value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
            value_36 = value_35
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "length", True)
            value_38 = 1.0
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_37, value_39, True)
            value_41 = value_40
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
            value_14 = value_42
        else:
            value_43 = local_t2p_l1423_b61c97da51_10
            value_14 = value_43
        value_44 = value_14
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3(state, local_t2p_l1608_e83a8139ff_0, local_t2p_l1609_1393d963e2_1, local_t2p_l1610_c5bb484954_2, local_t2p_l1611_a7bad2e2da_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3"
    if not _by_value:
        local_t2p_l1608_e83a8139ff_0 = local_t2p_l1608_e83a8139ff_0._value if not local_t2p_l1608_e83a8139ff_0._state else local_t2p_l1608_e83a8139ff_0.get()
        local_t2p_l1609_1393d963e2_1 = local_t2p_l1609_1393d963e2_1._value if not local_t2p_l1609_1393d963e2_1._state else local_t2p_l1609_1393d963e2_1.get()
        local_t2p_l1611_a7bad2e2da_3 = local_t2p_l1611_a7bad2e2da_3._value if not local_t2p_l1611_a7bad2e2da_3._state else local_t2p_l1611_a7bad2e2da_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3, unit_51fda80c043a, unit_8372636341b8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3 = True
    try:
        value_5 = local_t2p_l1611_a7bad2e2da_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1608_e83a8139ff_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1609_1393d963e2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1611_a7bad2e2da_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a(state, local_t2p_l1737_c8d83a8490_0, local_t2p_l1738_b927b68822_1, local_t2p_l1739_18e2cbe73b_2, local_t2p_l1740_c799d710c8_3, local_t2p_l1741_52cb2ec999_4, local_t2p_l1742_86d2310fff_5, local_t2p_l1743_be3afb5a83_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a"
    if not _by_value:
        local_t2p_l1740_c799d710c8_3 = local_t2p_l1740_c799d710c8_3._value if not local_t2p_l1740_c799d710c8_3._state else local_t2p_l1740_c799d710c8_3.get()
        local_t2p_l1741_52cb2ec999_4 = local_t2p_l1741_52cb2ec999_4._value if not local_t2p_l1741_52cb2ec999_4._state else local_t2p_l1741_52cb2ec999_4.get()
        local_t2p_l1742_86d2310fff_5 = local_t2p_l1742_86d2310fff_5._value if not local_t2p_l1742_86d2310fff_5._state else local_t2p_l1742_86d2310fff_5.get()
        local_t2p_l1743_be3afb5a83_6 = local_t2p_l1743_be3afb5a83_6._value if not local_t2p_l1743_be3afb5a83_6._state else local_t2p_l1743_be3afb5a83_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a, unit_1cd8e40752bf, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1744_8831f91762_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inner", False, True)
        local_t2p_l1745_aac493346b_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l1746_0f8e5d6a4a_12 = value_12
        value_14 = local_t2p_l1744_8831f91762_8
        value_15 = local_t2p_l1740_c799d710c8_3
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = local_t2p_l1745_aac493346b_10
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "processSchema", "processSchema", True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = local_t2p_l1744_8831f91762_8
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "innerType", True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l1741_52cb2ec999_4
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l1743_be3afb5a83_6
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_26, value_28, value_30], 3)
        local_t2p_l1747_13cc937230_31 = _Cell(value_31)
        value_33 = local_t2p_l1747_13cc937230_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_34, "processSchema", True, True)
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_35, True)
        value_37 = local_t2p_l1746_0f8e5d6a4a_12
        value_38 = local_t2p_l1741_52cb2ec999_4
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "seen", True)
        local_t2p_l1748_bf64237973_39 = value_39
        value_41 = local_t2p_l1748_bf64237973_39
        value_42 = "get"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l1749_56fde570e9_44 = value_44
        value_46 = local_t2p_l1748_bf64237973_39
        value_47 = local_t2p_l1749_56fde570e9_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l1750_e488db930d_48 = value_48
        value_50 = local_t2p_l1750_e488db930d_48
        value_51 = local_t2p_l1748_bf64237973_39
        value_52 = local_t2p_l1749_56fde570e9_44
        value_53 = local_t2p_l1740_c799d710c8_3
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l1751_5e65aafe8c_55 = _Cell(value_55)
        value_57 = local_t2p_l1751_5e65aafe8c_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_58, True)
        value_60 = value_59
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_60, True)
        value_62 = local_t2p_l1741_52cb2ec999_4
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "target", True)
        value_64 = "openapi-3.0"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_63, value_65, True)
        value_67 = value_66
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
        if value_69:
            value_70 = local_t2p_l1746_0f8e5d6a4a_12
            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
            local_t2p_l1752_a379a55461_71 = value_71
            value_73 = "ref"
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
            local_t2p_l1753_86c471d44f_74 = value_74
            value_76 = local_t2p_l1744_8831f91762_8
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "innerType", True)
            local_t2p_l1754_c6fa8987d4_78 = value_78
            value_80 = local_t2p_l1752_a379a55461_71
            value_81 = local_t2p_l1753_86c471d44f_74
            value_82 = local_t2p_l1754_c6fa8987d4_78
            value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_80, value_81, value_82, True, True)
            value_84 = local_t2p_l1754_c6fa8987d4_78
            value_85 = value_84
            value_86 = value_85
            value_87 = local_t2p_l1742_86d2310fff_5
            local_t2p_l1755_fd2098fd46_87 = value_87
            value_89 = "nullable"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            local_t2p_l1756_25fbec2ec3_90 = value_90
            value_92 = True
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
            local_t2p_l1757_1d9acc1885_93 = value_93
            value_95 = local_t2p_l1755_fd2098fd46_87
            value_96 = local_t2p_l1756_25fbec2ec3_90
            value_97 = local_t2p_l1757_1d9acc1885_93
            value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_95, value_96, value_97, True, True)
            value_99 = local_t2p_l1757_1d9acc1885_93
            value_100 = value_99
            value_101 = value_100
        else:
            value_102 = local_t2p_l1742_86d2310fff_5
            local_t2p_l1758_fe53652931_102 = value_102
            value_104 = "anyOf"
            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
            local_t2p_l1759_d77ab98d2b_105 = value_105
            value_107 = local_t2p_l1745_aac493346b_10
            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
            value_109 = _Cell(value_108)
            value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1760_a56754c5c5_110 = value_110
            value_112 = local_t2p_l1760_a56754c5c5_110
            value_113 = "null"
            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
            value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "type", value_114, True)
            value_116 = local_t2p_l1760_a56754c5c5_110
            value_117 = value_116
            value_118 = _Cell(value_117)
            value_119 = _Vector([value_109, value_118], 2)
            local_t2p_l1761_226bbb179e_119 = _Cell(value_119)
            value_121 = local_t2p_l1761_226bbb179e_119
            value_122 = value_121
            value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_122, True)
            local_t2p_l1762_7b5c061821_123 = value_123
            value_125 = local_t2p_l1758_fe53652931_102
            value_126 = local_t2p_l1759_d77ab98d2b_105
            value_127 = local_t2p_l1762_7b5c061821_123
            value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_125, value_126, value_127, True, True)
            value_129 = local_t2p_l1762_7b5c061821_123
            value_130 = value_129
            value_131 = value_130
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_132
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8(state, local_t2p_l1804_e97a3c71a2_0, local_t2p_l1805_e6b1443515_1, local_t2p_l1806_b3808705ac_2, local_t2p_l1807_3763327257_3, local_t2p_l1808_8d3b704df6_4, local_t2p_l1809_c7c1522d57_5, local_t2p_l1810_149d83d473_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8"
    if not _by_value:
        local_t2p_l1807_3763327257_3 = local_t2p_l1807_3763327257_3._value if not local_t2p_l1807_3763327257_3._state else local_t2p_l1807_3763327257_3.get()
        local_t2p_l1808_8d3b704df6_4 = local_t2p_l1808_8d3b704df6_4._value if not local_t2p_l1808_8d3b704df6_4._state else local_t2p_l1808_8d3b704df6_4.get()
        local_t2p_l1809_c7c1522d57_5 = local_t2p_l1809_c7c1522d57_5._value if not local_t2p_l1809_c7c1522d57_5._state else local_t2p_l1809_c7c1522d57_5.get()
        local_t2p_l1810_149d83d473_6 = local_t2p_l1810_149d83d473_6._value if not local_t2p_l1810_149d83d473_6._state else local_t2p_l1810_149d83d473_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8, unit_0ff292b212bb, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8372636341b8, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b7858ca8 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1811_fc8bc43709_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l1812_08ddfd15f3_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l1813_869e7240c7_12 = value_12
        value_14 = local_t2p_l1811_fc8bc43709_8
        value_15 = local_t2p_l1807_3763327257_3
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_zod", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "def", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17, True)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_19, "processSchema", "processSchema", True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = local_t2p_l1811_fc8bc43709_8
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "innerType", True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1808_8d3b704df6_4
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l1810_149d83d473_6
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_25, value_27, value_29], 3)
        local_t2p_l1814_a6b4e07565_30 = _Cell(value_30)
        value_32 = local_t2p_l1814_a6b4e07565_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_33, "processSchema", True, True)
        value_35 = local_t2p_l1812_08ddfd15f3_10
        value_36 = local_t2p_l1808_8d3b704df6_4
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "seen", True)
        local_t2p_l1815_54b1aa7ace_37 = value_37
        value_39 = local_t2p_l1815_54b1aa7ace_37
        value_40 = "get"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l1816_4de8ee08d1_42 = value_42
        value_44 = local_t2p_l1815_54b1aa7ace_37
        value_45 = local_t2p_l1816_4de8ee08d1_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l1817_f1d8fe27b6_46 = value_46
        value_48 = local_t2p_l1817_f1d8fe27b6_46
        value_49 = local_t2p_l1815_54b1aa7ace_37
        value_50 = local_t2p_l1816_4de8ee08d1_42
        value_51 = local_t2p_l1807_3763327257_3
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l1818_e739cb0fcb_53 = _Cell(value_53)
        value_55 = local_t2p_l1818_e739cb0fcb_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_56, True)
        value_58 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_58, True)
        value_60 = local_t2p_l1812_08ddfd15f3_10
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
        local_t2p_l1819_a9f6c5765b_61 = value_61
        value_63 = "ref"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        local_t2p_l1820_ade621eb4f_64 = value_64
        value_66 = local_t2p_l1811_fc8bc43709_8
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "innerType", True)
        local_t2p_l1821_0790a6e4dc_68 = value_68
        value_70 = local_t2p_l1819_a9f6c5765b_61
        value_71 = local_t2p_l1820_ade621eb4f_64
        value_72 = local_t2p_l1821_0790a6e4dc_68
        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_70, value_71, value_72, True, True)
        value_74 = local_t2p_l1821_0790a6e4dc_68
        value_75 = value_74
        value_76 = value_75
        value_77 = local_t2p_l1813_869e7240c7_12
        def value_78():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_78()
            return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21), (state, ))
        value_79 = value_78()
        value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:29326", "serializeDefaultValue", 5.0, "function serializeDefaultValue(value, schema, ctx, json, params) {\n    let unrepresentable = false;\n    const serialized = JSON.stringify(value, (_, val) => {\n        if (typeof val !== \"bigint\")\n            return val;\n        unrepresentable = true;\n        return null;\n    });\n    if (!unrepresentable)\n        return JSON.parse(serialized);\n    handleUnrepresentable(schema, ctx, json, params, \"BigInt defaults cannot be represented in JSON Schema\");\n    return UNREPRESENTABLE_DEFAULT;\n}", True, True, value_79, True)
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_82 = local_t2p_l1811_fc8bc43709_8
        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "defaultValue", True)
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l1807_3763327257_3
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l1808_8d3b704df6_4
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l1809_c7c1522d57_5
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l1810_149d83d473_6
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_85, value_87, value_89, value_91, value_93], 5)
        local_t2p_l1822_f71eb15f2a_94 = _Cell(value_94)
        value_96 = local_t2p_l1822_f71eb15f2a_94
        value_97 = value_96
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_80, value_81, value_97, "serializeDefaultValue", True, True)
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_98, True)
        value_100 = local_t2p_l1813_869e7240c7_12
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        value_102 = state.global____npm_cache_packages_e149b34141797f1bdf_a07d1cc710
        value_102 = value_102._value if not value_102._state else value_102.get()
        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_102, "UNREPRESENTABLE_DEFAULT", True)
        value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_101, value_103, True)
        value_105 = not (value_104)
        value_106 = value_105
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_109 = local_t2p_l1809_c7c1522d57_5
            local_t2p_l1823_5641d3b67c_109 = value_109
            value_111 = "default"
            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
            local_t2p_l1824_952d32cf88_112 = value_112
            value_114 = local_t2p_l1813_869e7240c7_12
            value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
            local_t2p_l1825_e924b29b3d_115 = value_115
            value_117 = local_t2p_l1823_5641d3b67c_109
            value_118 = local_t2p_l1824_952d32cf88_112
            value_119 = local_t2p_l1825_e924b29b3d_115
            value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_117, value_118, value_119, True, True)
            value_121 = local_t2p_l1825_e924b29b3d_115
            value_122 = value_121
            value_123 = value_122
        else:
            pass
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_124
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa23a79562 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_55ef5b3669
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f5c375398 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "voidProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a = False
def fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6f0f2777a = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "allProcessors", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
