# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b = False
def fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b, unit_005216e835cd, unit_0111cc627ba1, unit_0463b670ff90, unit_058156cdbad6, unit_0a77bd71d1d8, unit_0fef611732e0, unit_127e8c24a0bf, unit_12b0ef02a5a8, unit_18f768dfdf25, unit_19b98a17c289, unit_20f30b480c1a, unit_26259e8f7406, unit_2a39641ce2f6, unit_2d41c47ceb41, unit_2deea33bc285, unit_2e0529085379, unit_3875d004f573, unit_41471a5d8397, unit_516abb550b9f, unit_540a41a2a18e, unit_553510d78d10, unit_58b9d77fcb4a, unit_5b0b59b50177, unit_6001769cfda8, unit_632b61e3023d, unit_77fde12318e3, unit_7c9560ddd99a, unit_8c9b60e5ae81, unit_8d35070f67eb, unit_917a7dc62427, unit_93ed5bd6c72f, unit_950bffa721fc, unit_96487487ce8d, unit_9acc394043da, unit_9b7bafce8b74, unit_a6f5a8e10206, unit_a780b84456e1, unit_ab076f01c3db, unit_b12354d4526c, unit_b360ba46da01, unit_b4c228e9c12f, unit_b7c5d2c05998, unit_ba721ce511fa, unit_c53a62c4c849, unit_c71fd67f6eb3, unit_c75a7bb23dd6, unit_cbe3f8350142, unit_cf36e1194fbc, unit_d2f7105b85e5, unit_d30017f8695d, unit_d4187c655ec0, unit_d44011304e72, unit_db8cb4662fc5, unit_e27e44918856, unit_ea4683125f89, unit_ec6c269168f1, unit_ed42e4ed6da8, unit_eea351887fe8, unit_f0d82936a0cb, unit_f190c36a613f, unit_f92515fa1d70, unit_fe278585721a, unit_fe6b6499675c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b:
        from pcc_npm_zod.units.v4.locales import ne_c4642e0a31 as unit_005216e835cd
        from pcc_npm_zod.units.v4.locales import kh_fe63a61787 as unit_0111cc627ba1
        from pcc_npm_zod.units.v4.locales import ca_a4ab2300e1 as unit_0463b670ff90
        from pcc_npm_zod.units.v4.locales import mk_4809baa333 as unit_058156cdbad6
        from pcc_npm_zod.units.v4.locales import vi_6947a267e8 as unit_0a77bd71d1d8
        from pcc_npm_zod.units.v4.locales import tg_ed169afe4b as unit_0fef611732e0
        from pcc_npm_zod.units.v4.locales import id_fcda321e7e as unit_127e8c24a0bf
        from pcc_npm_zod.units.v4.locales import th_087c126677 as unit_12b0ef02a5a8
        from pcc_npm_zod.units.v4.locales import he_51367a3fee as unit_18f768dfdf25
        from pcc_npm_zod.units.v4.locales import gu_f87b5a73f0 as unit_19b98a17c289
        from pcc_npm_zod.units.v4.locales import eo_5db283f138 as unit_20f30b480c1a
        from pcc_npm_zod.units.v4.locales import az_8db0f42a99 as unit_26259e8f7406
        from pcc_npm_zod.units.v4.locales import ur_228787fcb7 as unit_2a39641ce2f6
        from pcc_npm_zod.units.v4.locales import no_99dfc27c19 as unit_2d41c47ceb41
        from pcc_npm_zod.units.v4.locales import km_03d2823e7d as unit_2deea33bc285
        from pcc_npm_zod.units.v4.locales import pl_8f79640c2c as unit_2e0529085379
        from pcc_npm_zod.units.v4.locales import ota_8dd6c46aa4 as unit_3875d004f573
        from pcc_npm_zod.units.v4.locales import nl_ba746a31b9 as unit_41471a5d8397
        from pcc_npm_zod.units.v4.locales import fr_CA_f57d6c128f as unit_516abb550b9f
        from pcc_npm_zod.units.v4.locales import ka_5bc3b3eaf4 as unit_540a41a2a18e
        from pcc_npm_zod.units.v4.locales import tr_e89a0ff754 as unit_553510d78d10
        from pcc_npm_zod.units.v4.locales import el_625f60959f as unit_58b9d77fcb4a
        from pcc_npm_zod.units.v4.locales import ru_d7ea404f71 as unit_5b0b59b50177
        from pcc_npm_zod.units.v4.locales import yo_2ee07c4d60 as unit_6001769cfda8
        from pcc_npm_zod.units.v4.locales import en_1d3ac7ccf9 as unit_632b61e3023d
        from pcc_npm_zod.units.v4.locales import uz_2e927d5e83 as unit_77fde12318e3
        from pcc_npm_zod.units.v4.locales import ja_f8f56b1ffc as unit_7c9560ddd99a
        from pcc_npm_zod.units.v4.locales import bg_aecab6aca4 as unit_8c9b60e5ae81
        from pcc_npm_zod.units.v4.locales import be_24789a4472 as unit_8d35070f67eb
        from pcc_npm_zod.units.v4.locales import hy_6607a5ba73 as unit_917a7dc62427
        from pcc_npm_zod.units.v4.locales import ckb_20964ede01 as unit_93ed5bd6c72f
        from pcc_npm_zod.units.v4.locales import sv_80ecfb2d2c as unit_950bffa721fc
        from pcc_npm_zod.units.v4.locales import it_a2ebcde5fd as unit_96487487ce8d
        from pcc_npm_zod.units.v4.locales import ko_e700fdbcf5 as unit_9acc394043da
        from pcc_npm_zod.units.v4.locales import hi_1852253f8f as unit_9b7bafce8b74
        from pcc_npm_zod.units.v4.locales import ua_586a9b362b as unit_a6f5a8e10206
        from pcc_npm_zod.units.v4.locales import es_aa83c357ca as unit_a780b84456e1
        from pcc_npm_zod.units.v4.locales import ro_f4d893a648 as unit_ab076f01c3db
        from pcc_npm_zod.units.v4.locales import ms_fc32eec254 as unit_b12354d4526c
        from pcc_npm_zod.units.v4.locales import pt_c692c2ba3a as unit_b360ba46da01
        from pcc_npm_zod.units.v4.locales import hr_09aae6db7a as unit_b4c228e9c12f
        from pcc_npm_zod.units.v4.locales import de_e81d42273f as unit_b7c5d2c05998
        from pcc_npm_zod.units.v4.locales import pt_BR_f1e074befb as unit_ba721ce511fa
        from pcc_npm_zod.units.v4.locales import bn_14af86ff76 as unit_c53a62c4c849
        from pcc_npm_zod.units.v4.locales import source_is_a937e50257 as unit_c71fd67f6eb3
        from pcc_npm_zod.units.v4.locales import zh_TW_32c1d3cd56 as unit_c75a7bb23dd6
        from pcc_npm_zod.units.v4.locales import nn_aa4c1fd06a as unit_cbe3f8350142
        from pcc_npm_zod.units.v4.locales import zh_CN_86fb699cbe as unit_cf36e1194fbc
        from pcc_npm_zod.units.v4.locales import uk_09eae3ed43 as unit_d2f7105b85e5
        from pcc_npm_zod.units.v4.locales import cs_e16bdb35d3 as unit_d30017f8695d
        from pcc_npm_zod.units.v4.locales import tk_9b974ac247 as unit_d4187c655ec0
        from pcc_npm_zod.units.v4.locales import sk_f75e0c8ee3 as unit_d44011304e72
        from pcc_npm_zod.units.v4.locales import fr_1acd81cd4b as unit_db8cb4662fc5
        from pcc_npm_zod.units.v4.locales import da_bc0438016d as unit_e27e44918856
        from pcc_npm_zod.units.v4.locales import ps_9b533903b4 as unit_ea4683125f89
        from pcc_npm_zod.units.v4.locales import ar_be8c373a1d as unit_ec6c269168f1
        from pcc_npm_zod.units.v4.locales import fa_1f668c0295 as unit_ed42e4ed6da8
        from pcc_npm_zod.units.v4.locales import lt_85e2c08cc6 as unit_eea351887fe8
        from pcc_npm_zod.units.v4.locales import sl_9790c5932e as unit_f0d82936a0cb
        from pcc_npm_zod.units.v4.locales import ta_440e239132 as unit_f190c36a613f
        from pcc_npm_zod.units.v4.locales import kn_9866eb5265 as unit_f92515fa1d70
        from pcc_npm_zod.units.v4.locales import fi_53dabd1fab as unit_fe278585721a
        from pcc_npm_zod.units.v4.locales import hu_9fd75ecfe5 as unit_fe6b6499675c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6fcd75122b = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ad8253b26d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_61492f2a4a
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb45adb56
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_572442a094
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_fa68f27450
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_d3a49d7b41
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = _Cell(value_13)
        value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_976fcb7371
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = _Cell(value_15)
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_83b60abd47
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = _Cell(value_17)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_318f427093
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_a429e73c1a
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = _Cell(value_21)
        value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_eac3bebfe7
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = _Cell(value_23)
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_52f3bd0982
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = _Cell(value_25)
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_6610d50077
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = _Cell(value_27)
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_c96efbc662
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = _Cell(value_29)
        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_c50d02515e
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = _Cell(value_31)
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_d9578d6077
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = _Cell(value_33)
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_92b8ca4916
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = _Cell(value_35)
        value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_0bb74348e2
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = _Cell(value_37)
        value_39 = state.global____npm_cache_packages_e149b34141797f1bdf_8366924609
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = _Cell(value_39)
        value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_7435d226f0
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = _Cell(value_41)
        value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_a183d6824a
        value_43 = value_43._value if not value_43._state else value_43.get()
        value_44 = _Cell(value_43)
        value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_afb1278ea8
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = _Cell(value_45)
        value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = _Cell(value_47)
        value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_d456388258
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = _Cell(value_49)
        value_51 = state.global____npm_cache_packages_e149b34141797f1bdf_1a1271a18a
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = _Cell(value_51)
        value_53 = state.global____npm_cache_packages_e149b34141797f1bdf_1503d6912b
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = _Cell(value_53)
        value_55 = state.global____npm_cache_packages_e149b34141797f1bdf_6dc6bd041a
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = _Cell(value_55)
        value_57 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = _Cell(value_57)
        value_59 = state.global____npm_cache_packages_e149b34141797f1bdf_801064d563
        value_59 = value_59._value if not value_59._state else value_59.get()
        value_60 = _Cell(value_59)
        value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_4f2bc32d28
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = _Cell(value_61)
        value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_a16c03eb9a
        value_63 = value_63._value if not value_63._state else value_63.get()
        value_64 = _Cell(value_63)
        value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_d8344cc889
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = _Cell(value_65)
        value_67 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = _Cell(value_67)
        value_69 = state.global____npm_cache_packages_e149b34141797f1bdf_d91c459df5
        value_69 = value_69._value if not value_69._state else value_69.get()
        value_70 = _Cell(value_69)
        value_71 = state.global____npm_cache_packages_e149b34141797f1bdf_b0124a2ee0
        value_71 = value_71._value if not value_71._state else value_71.get()
        value_72 = _Cell(value_71)
        value_73 = state.global____npm_cache_packages_e149b34141797f1bdf_8fa9bca70c
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = _Cell(value_73)
        value_75 = state.global____npm_cache_packages_e149b34141797f1bdf_eeb89b1b0d
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = _Cell(value_75)
        value_77 = state.global____npm_cache_packages_e149b34141797f1bdf_9a7885c19f
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = _Cell(value_77)
        value_79 = state.global____npm_cache_packages_e149b34141797f1bdf_4df1b5b59b
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = _Cell(value_79)
        value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_253c6beebd
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = _Cell(value_81)
        value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_67662605d2
        value_83 = value_83._value if not value_83._state else value_83.get()
        value_84 = _Cell(value_83)
        value_85 = state.global____npm_cache_packages_e149b34141797f1bdf_97fc3ff9eb
        value_85 = value_85._value if not value_85._state else value_85.get()
        value_86 = _Cell(value_85)
        value_87 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38
        value_87 = value_87._value if not value_87._state else value_87.get()
        value_88 = _Cell(value_87)
        value_89 = state.global____npm_cache_packages_e149b34141797f1bdf_e68a9a8f5b
        value_89 = value_89._value if not value_89._state else value_89.get()
        value_90 = _Cell(value_89)
        value_91 = state.global____npm_cache_packages_e149b34141797f1bdf_a3e2a3301a
        value_91 = value_91._value if not value_91._state else value_91.get()
        value_92 = _Cell(value_91)
        value_93 = state.global____npm_cache_packages_e149b34141797f1bdf_9d3d8bf5d2
        value_93 = value_93._value if not value_93._state else value_93.get()
        value_94 = _Cell(value_93)
        value_95 = state.global____npm_cache_packages_e149b34141797f1bdf_8350104cd5
        value_95 = value_95._value if not value_95._state else value_95.get()
        value_96 = _Cell(value_95)
        value_97 = state.global____npm_cache_packages_e149b34141797f1bdf_2b4a813708
        value_97 = value_97._value if not value_97._state else value_97.get()
        value_98 = _Cell(value_97)
        value_99 = state.global____npm_cache_packages_e149b34141797f1bdf_d03db1eca0
        value_99 = value_99._value if not value_99._state else value_99.get()
        value_100 = _Cell(value_99)
        value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_10de882f19
        value_101 = value_101._value if not value_101._state else value_101.get()
        value_102 = _Cell(value_101)
        value_103 = state.global____npm_cache_packages_e149b34141797f1bdf_b5e005a5e9
        value_103 = value_103._value if not value_103._state else value_103.get()
        value_104 = _Cell(value_103)
        value_105 = state.global____npm_cache_packages_e149b34141797f1bdf_69b63917e8
        value_105 = value_105._value if not value_105._state else value_105.get()
        value_106 = _Cell(value_105)
        value_107 = state.global____npm_cache_packages_e149b34141797f1bdf_25daf8d73d
        value_107 = value_107._value if not value_107._state else value_107.get()
        value_108 = _Cell(value_107)
        value_109 = state.global____npm_cache_packages_e149b34141797f1bdf_6b67b3fd91
        value_109 = value_109._value if not value_109._state else value_109.get()
        value_110 = _Cell(value_109)
        value_111 = state.global____npm_cache_packages_e149b34141797f1bdf_c5e90b9df9
        value_111 = value_111._value if not value_111._state else value_111.get()
        value_112 = _Cell(value_111)
        value_113 = state.global____npm_cache_packages_e149b34141797f1bdf_b407acd342
        value_113 = value_113._value if not value_113._state else value_113.get()
        value_114 = _Cell(value_113)
        value_115 = state.global____npm_cache_packages_e149b34141797f1bdf_d7c005b397
        value_115 = value_115._value if not value_115._state else value_115.get()
        value_116 = _Cell(value_115)
        value_117 = state.global____npm_cache_packages_e149b34141797f1bdf_a970a3eb4c
        value_117 = value_117._value if not value_117._state else value_117.get()
        value_118 = _Cell(value_117)
        value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_54639c76b5
        value_119 = value_119._value if not value_119._state else value_119.get()
        value_120 = _Cell(value_119)
        value_121 = state.global____npm_cache_packages_e149b34141797f1bdf_f32f7339cd
        value_121 = value_121._value if not value_121._state else value_121.get()
        value_122 = _Cell(value_121)
        value_123 = state.global____npm_cache_packages_e149b34141797f1bdf_44bb6100b4
        value_123 = value_123._value if not value_123._state else value_123.get()
        value_124 = _Cell(value_123)
        value_125 = state.global____npm_cache_packages_e149b34141797f1bdf_c2beb5f5ec
        value_125 = value_125._value if not value_125._state else value_125.get()
        value_126 = _Cell(value_125)
        value_127 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126], 63)
        local_t2p_l1_135d58562b_127 = _Cell(value_127)
        value_129 = local_t2p_l1_135d58562b_127
        return value_129
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_a9c17e3fd7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9c17e3fd7"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d3577e55a = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d3577e55a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d3577e55a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d3577e55a, unit_c53a62c4c849
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d3577e55a:
        from pcc_npm_zod.units.v4.locales import bn_14af86ff76 as unit_c53a62c4c849
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d3577e55a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_572442a094
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e3e04c9b2a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e3e04c9b2a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e3e04c9b2a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3e04c9b2a, unit_516abb550b9f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3e04c9b2a:
        from pcc_npm_zod.units.v4.locales import fr_CA_f57d6c128f as unit_516abb550b9f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3e04c9b2a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_92b8ca4916
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe234aca20 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe234aca20(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe234aca20"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe234aca20, unit_7c9560ddd99a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe234aca20:
        from pcc_npm_zod.units.v4.locales import ja_f8f56b1ffc as unit_7c9560ddd99a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe234aca20 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6dc6bd041a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_724d78037e = False
def fn____npm_cache_packages_e149b34141797f1bdf_724d78037e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_724d78037e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_724d78037e, unit_41471a5d8397
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_724d78037e:
        from pcc_npm_zod.units.v4.locales import nl_ba746a31b9 as unit_41471a5d8397
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_724d78037e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_eeb89b1b0d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f5c0b71c1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f5c0b71c1a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f5c0b71c1a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5c0b71c1a, unit_ab076f01c3db
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5c0b71c1a:
        from pcc_npm_zod.units.v4.locales import ro_f4d893a648 as unit_ab076f01c3db
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5c0b71c1a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a3e2a3301a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5be40f76 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab5be40f76(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab5be40f76"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5be40f76, unit_54b5f5c2c190
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5be40f76:
        from pcc_npm_zod.units.v4.locales.index_d4b8b20f21.functions import part_1 as unit_54b5f5c2c190
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5be40f76 = True
    try:
        value_1 = unit_54b5f5c2c190.fn____npm_cache_packages_e149b34141797f1bdf_382b2d9a71(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
