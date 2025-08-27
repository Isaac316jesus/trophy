{
 "cells": [
  {
   "cell_type": "code",
   "id": "initial_id",
   "metadata": {
    "collapsed": true,
    "ExecuteTime": {
     "end_time": "2025-08-27T19:34:13.918590Z",
     "start_time": "2025-08-27T19:33:41.530303Z"
    }
   },
   "source": [
    "# Ballon dor system\n",
    "player1 = input(\"enter player1 name?: \").strip().title()\n",
    "goals = int(input(f\"enter goals scored for {player1}\"))\n",
    "assists = int(input(f\"enter assists did {player1} provide\"))\n",
    "chances_created = int(input(f\" How many chances did {player1} create\"))\n",
    "titles =  int(input(f\"how many trophies did {player1} win with his team\"))\n",
    "\n",
    "player2 = input(\"enter player2 name?: \").strip().title()\n",
    "goals1 = int(input(f\"enter goals scored for {player2}\"))\n",
    "assists1 = int(input(f\"enter assists did {player2} provide\"))\n",
    "chances_created1 = int(input(f\" How many chances did {player2} create\"))\n",
    "titles1 =  int(input(f\"how many trophies did {player2} win with his team\"))\n",
    "\n",
    "\n",
    "count1 = 0\n",
    "count2 = 0\n",
    "\n",
    "# Checking who is the best striker\n",
    "if player1[0] > player2[0]:\n",
    "    print(f\"{player1} superior goalscorer\")\n",
    "    count1+=3\n",
    "elif player1[0] == player2[0]:\n",
    "    print(\"equal in attacking threat\")\n",
    "    count1+=3\n",
    "    count2+=3\n",
    "else:\n",
    "    print(f\"{player2} superior striker\")\n",
    "    count2+=3\n",
    "# Checking which player is the best playmaker\n",
    "if player1[1] > player2[1]:\n",
    "    print(f\"{player1} better playmaker\")\n",
    "    count1+=6\n",
    "elif player1[1] == player2[1]:\n",
    "    print(\"equal in providing goal opportunities\")\n",
    "    count1+=6\n",
    "    count2+=6\n",
    "else:\n",
    "    print(f\"{player2} is better provider to teammates\")\n",
    "    count2+=6\n",
    "\n",
    "# Checking which player created the most chances\n",
    "if player1[2] > player2[2]:\n",
    "    print(f\"{player1} less selfish\")\n",
    "    count1+=2\n",
    "elif player1[2] == player2[2]:\n",
    "    print(\"equal in chances created\")\n",
    "    count1+=2\n",
    "    count2+=2\n",
    "else:\n",
    "    print(f\"{player2} superior at creating chances\")\n",
    "    count2+=2\n",
    "\n",
    "# Who won the most trophies\n",
    "if player1[3] > player2[3]:\n",
    "    print(f\"{player1} better teamworker for trophies\")\n",
    "    count1+=6\n",
    "elif player1[3] == player2[3]:\n",
    "    print(\"equal\")\n",
    "    count1+=6\n",
    "    count2+=6\n",
    "else:\n",
    "    print(f\"{player2} is better for team to win trophies\")\n",
    "    count2+=6\n",
    "\n",
    "\n",
    "if player1 > player2:\n",
    "    print(f\"{player1} is a far superior player individually who had {count1}points\")\n",
    "elif player1 < player2:\n",
    "    print(f\"{player2} is a far superior player individually who had {count2}points\")\n",
    "elif player1 == player2:\n",
    "    print(\"equal, sudden death!!\")\n",
    "\n",
    "\n",
    "\n",
    "\n"
   ],
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Shave superior striker\n",
      "Isaac better playmaker\n",
      "equal in chances created\n",
      "Shave is better for team to win trophies\n",
      "Shave is a far superior player individually who had 11points\n"
     ]
    }
   ],
   "execution_count": 3
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.563162Z",
     "start_time": "2025-08-27T18:31:24.560994Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "86b480374f633e2f",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.659417Z",
     "start_time": "2025-08-27T18:31:24.656478Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "eecacd0d0a9510d8",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.720111Z",
     "start_time": "2025-08-27T18:31:24.717775Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "54b8a4f4546122d0",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.767259Z",
     "start_time": "2025-08-27T18:31:24.764363Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "5e1d9b90a4422dc4",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.795747Z",
     "start_time": "2025-08-27T18:31:24.792822Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "8fba929245dfa596",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.830773Z",
     "start_time": "2025-08-27T18:31:24.828648Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "88742182ebd81c54",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {
    "ExecuteTime": {
     "end_time": "2025-08-27T18:31:24.873945Z",
     "start_time": "2025-08-27T18:31:24.871634Z"
    }
   },
   "cell_type": "code",
   "source": "",
   "id": "68a2b0a3a508cc3f",
   "outputs": [],
   "execution_count": null
  },
  {
   "metadata": {},
   "cell_type": "code",
   "outputs": [],
   "execution_count": null,
   "source": "",
   "id": "9377b4ff79a4b082"
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 2
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython2",
   "version": "2.7.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
