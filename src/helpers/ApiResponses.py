from rest_framework.response import Response
from rest_framework import status

class ApiResponses:
    @staticmethod
    def success(msg, data={}, status_code=status.HTTP_200_OK):
        return Response(
            {
                'msg': msg,
                'data': data,
                'statusCode': status_code
            },
            status=status_code
        )

    @staticmethod
    def created(msg, data={}):
        return ApiResponses.success(msg, data, status.HTTP_201_CREATED)
    
    @staticmethod
    def accepted(msg, data={}):
        return ApiResponses.success(msg, data, status.HTTP_202_ACCEPTED)

    @staticmethod
    def noContent(msg, data={}):
        return ApiResponses.success(msg, data, status.HTTP_204_NO_CONTENT)

    @staticmethod
    def badRequest(msg, data={}):
        return ApiResponses.error(msg, data, status.HTTP_400_BAD_REQUEST)

    @staticmethod
    def unauthorized(msg, data={}):
        return ApiResponses.error(msg, data, status.HTTP_401_UNAUTHORIZED)

    @staticmethod
    def forbidden(msg, data={}):
        return ApiResponses.error(msg, data, status.HTTP_403_FORBIDDEN)

    @staticmethod
    def notFound(msg, data={}):
        return ApiResponses.error(msg, data, status.HTTP_404_NOT_FOUND)

    @staticmethod
    def internalServerError(msg, data={}):
        return ApiResponses.error(msg, data, status.HTTP_500_INTERNAL_SERVER_ERROR)

    @staticmethod
    def error(msg, data={}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR):
        return Response(
            {
                'msg': msg,
                'data': data,
                'statusCode': status_code
            },
            status=status_code
        )
