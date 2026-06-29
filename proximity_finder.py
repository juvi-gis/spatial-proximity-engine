# This script locates the nearest restaurants

"""
Model exported as python.
Name : Fast_Food
Group : 
With QGIS : 34404
"""

from typing import Any, Optional

from qgis.core import QgsProcessing
from qgis.core import QgsProcessingAlgorithm
from qgis.core import QgsProcessingContext
from qgis.core import QgsProcessingFeedback, QgsProcessingMultiStepFeedback
from qgis.core import QgsProcessingParameterVectorLayer
from qgis.core import QgsProcessingParameterFeatureSink
from qgis import processing


class Fast_food(QgsProcessingAlgorithm):

    def initAlgorithm(self, config: Optional[dict[str, Any]] = None):
        self.addParameter(QgsProcessingParameterVectorLayer('kfc', 'KFC', types=[QgsProcessing.TypeVectorPoint], defaultValue=None))
        self.addParameter(QgsProcessingParameterVectorLayer('mc_donalds', 'Mc donalds', types=[QgsProcessing.TypeVectorPoint], defaultValue=None))
        self.addParameter(QgsProcessingParameterVectorLayer('my_location', 'My Location', types=[QgsProcessing.TypeVectorPoint], defaultValue=None))
        self.addParameter(QgsProcessingParameterVectorLayer('steers', 'Steers', types=[QgsProcessing.TypeVectorPoint], defaultValue=None))
        self.addParameter(QgsProcessingParameterFeatureSink('Nearest_kfc', 'Nearest_KFC', optional=True, type=QgsProcessing.TypeVectorAnyGeometry, createByDefault=True, defaultValue=None))
        self.addParameter(QgsProcessingParameterFeatureSink('Nearest_steers', 'Nearest_Steers', optional=True, type=QgsProcessing.TypeVectorAnyGeometry, createByDefault=True, defaultValue='TEMPORARY_OUTPUT'))
        self.addParameter(QgsProcessingParameterFeatureSink('Nearest_mc_donalds', 'Nearest_MC_Donalds', optional=True, type=QgsProcessing.TypeVectorAnyGeometry, createByDefault=True, defaultValue=None))
        self.addParameter(QgsProcessingParameterFeatureSink('All_nearest_lines', 'all_nearest_lines', type=QgsProcessing.TypeVectorAnyGeometry, createByDefault=True, defaultValue=None))
        self.addParameter(QgsProcessingParameterFeatureSink('Line_to_steers', 'Line_to_Steers', type=QgsProcessing.TypeVectorLine, createByDefault=True, defaultValue='TEMPORARY_OUTPUT'))
        self.addParameter(QgsProcessingParameterFeatureSink('Line_to_kfc', 'Line_To_KFC', type=QgsProcessing.TypeVectorLine, createByDefault=True, defaultValue=None))
        self.addParameter(QgsProcessingParameterFeatureSink('Line_to_mc_donalds', 'Line_to_MC_Donalds', type=QgsProcessing.TypeVectorLine, createByDefault=True, defaultValue=None))

    def processAlgorithm(self, parameters: dict[str, Any], context: QgsProcessingContext, model_feedback: QgsProcessingFeedback) -> dict[str, Any]:
        # Use a multi-step feedback, so that individual child algorithm progress reports are adjusted for the
        # overall progress through the model
        feedback = QgsProcessingMultiStepFeedback(7, model_feedback)
        results = {}
        outputs = {}

        # Distance to nearest hub (line to hub)
        alg_params = {
            'FIELD': 'brand',
            'HUBS': parameters['steers'],
            'INPUT': parameters['my_location'],
            'UNIT': 0,  # Meters
            'OUTPUT': parameters['Line_to_steers']
        }
        outputs['DistanceToNearestHubLineToHub'] = processing.run('qgis:distancetonearesthublinetohub', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['Line_to_steers'] = outputs['DistanceToNearestHubLineToHub']['OUTPUT']

        feedback.setCurrentStep(1)
        if feedback.isCanceled():
            return {}

        # Join attributes by nearest
        alg_params = {
            'DISCARD_NONMATCHING': True,
            'FIELDS_TO_COPY': [''],
            'INPUT': parameters['my_location'],
            'INPUT_2': parameters['steers'],
            'MAX_DISTANCE': None,
            'NEIGHBORS': 1,
            'PREFIX': None,
            'OUTPUT': parameters['Nearest_steers']
        }
        outputs['JoinAttributesByNearest_2'] = processing.run('native:joinbynearest', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['Nearest_steers'] = outputs['JoinAttributesByNearest_2']['OUTPUT']

        feedback.setCurrentStep(2)
        if feedback.isCanceled():
            return {}

        # Distance to nearest hub (line to hub)
        alg_params = {
            'FIELD': 'brand',
            'HUBS': parameters['mc_donalds'],
            'INPUT': parameters['my_location'],
            'UNIT': 0,  # Meters
            'OUTPUT': parameters['Line_to_mc_donalds']
        }
        outputs['DistanceToNearestHubLineToHub_3'] = processing.run('qgis:distancetonearesthublinetohub', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['Line_to_mc_donalds'] = outputs['DistanceToNearestHubLineToHub_3']['OUTPUT']

        feedback.setCurrentStep(3)
        if feedback.isCanceled():
            return {}

        # Distance to nearest hub (line to hub)
        alg_params = {
            'FIELD': 'brand',
            'HUBS': parameters['kfc'],
            'INPUT': parameters['my_location'],
            'UNIT': 0,  # Meters
            'OUTPUT': parameters['Line_to_kfc']
        }
        outputs['DistanceToNearestHubLineToHub_2'] = processing.run('qgis:distancetonearesthublinetohub', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['Line_to_kfc'] = outputs['DistanceToNearestHubLineToHub_2']['OUTPUT']

        feedback.setCurrentStep(4)
        if feedback.isCanceled():
            return {}

        # Join attributes by nearest
        alg_params = {
            'DISCARD_NONMATCHING': True,
            'FIELDS_TO_COPY': [''],
            'INPUT': parameters['my_location'],
            'INPUT_2': parameters['mc_donalds'],
            'MAX_DISTANCE': None,
            'NEIGHBORS': 1,
            'PREFIX': None,
            'OUTPUT': parameters['Nearest_mc_donalds']
        }
        outputs['JoinAttributesByNearest_3'] = processing.run('native:joinbynearest', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['Nearest_mc_donalds'] = outputs['JoinAttributesByNearest_3']['OUTPUT']

        feedback.setCurrentStep(5)
        if feedback.isCanceled():
            return {}

        # Join attributes by nearest
        alg_params = {
            'DISCARD_NONMATCHING': True,
            'FIELDS_TO_COPY': [''],
            'INPUT': parameters['my_location'],
            'INPUT_2': parameters['kfc'],
            'MAX_DISTANCE': None,
            'NEIGHBORS': 1,
            'PREFIX': None,
            'OUTPUT': parameters['Nearest_kfc']
        }
        outputs['JoinAttributesByNearest'] = processing.run('native:joinbynearest', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['Nearest_kfc'] = outputs['JoinAttributesByNearest']['OUTPUT']

        feedback.setCurrentStep(6)
        if feedback.isCanceled():
            return {}

        # Merge vector layers
        alg_params = {
            'ADD_SOURCE_FIELDS': True,
            'CRS': None,
            'LAYERS': [outputs['DistanceToNearestHubLineToHub']['OUTPUT'],outputs['DistanceToNearestHubLineToHub_2']['OUTPUT'],outputs['DistanceToNearestHubLineToHub_3']['OUTPUT']],
            'OUTPUT': parameters['All_nearest_lines']
        }
        outputs['MergeVectorLayers'] = processing.run('native:mergevectorlayers', alg_params, context=context, feedback=feedback, is_child_algorithm=True)
        results['All_nearest_lines'] = outputs['MergeVectorLayers']['OUTPUT']
        return results

    def name(self) -> str:
        return 'Fast_Food'

    def displayName(self) -> str:
        return 'Fast_Food'

    def group(self) -> str:
        return ''

    def groupId(self) -> str:
        return ''

    def createInstance(self):
        return self.__class__()
